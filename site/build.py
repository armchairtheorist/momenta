#!/usr/bin/env python3
"""Builds the CrossCut rules site into ./book using mdBook.

    python3 site/build.py            build everything (what GitHub Pages publishes)
    python3 site/build.py --local    same, but keep ".html" in links so the
                                     result can be opened straight from disk

Layout of the published site:

    /                       redirects to the newest release, or to /dev/ if none
    /dev/                   the current state of the working tree (main)
    /<X.Y>/                 one frozen copy per release tag vX.Y
    /<version>/rules/<chapter>     chapter order comes from rules/contents.md
    /<version>/compendium/<section>/       a compendium section's landing page (<section>/index.md)
    /<version>/compendium/<section>/<page> page order and sidebar grouping come from compendium/contents.md

A release is any git tag named vX.Y (or vX.Y.Z) that contains
rules/contents.md. Tags older than this layout are skipped.
The footer on every page comes from site/footer.html.
"""
import io, os, re, shutil, subprocess, sys, tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "book")
STAGE = os.path.join(ROOT, ".build")
DEV = "dev"

# The compendium sidebar comes from compendium/contents.md. This list is only used for a
# release tagged before that file existed, when each compendium was a single page.
LEGACY_COMPENDIUMS = [
    ("Archetypes", "archetypes.md"),
    ("Masteries", "masteries.md"),
    ("Equipment", "equipment.md"),
    ("Spellcasting", "spellcasting.md"),
    ("Limit Breaks", "limit-breaks.md"),
    ("Bestiary", "bestiary.md"),
    ("Pregenerated Characters", "characters.md"),
]

REDIRECT = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>CrossCut</title>
<link rel="canonical" href="{to}">
<meta http-equiv="refresh" content="0; url={to}">
<script>location.replace("{to}" + location.hash);</script>
</head><body><p>Continue to <a href="{to}">the CrossCut rules</a>.</p></body></html>
"""


def git(*args, **kw):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, **kw)


def releases():
    """[(label, tag)] for every release tag that has the current layout, oldest first."""
    found = []
    for tag in git("tag", "-l", "v*", text=True).stdout.split():
        m = re.fullmatch(r"v(\d+(?:\.\d+)+)", tag)
        if not m:
            continue
        if git("cat-file", "-e", f"{tag}:rules/contents.md").returncode != 0:
            continue
        found.append((tuple(int(n) for n in m.group(1).split(".")), m.group(1), tag))
    return [(label, tag) for _, label, tag in sorted(found)]


def compendium_summary(dest, strict):
    """SUMMARY.md lines for the compendium, and its first page (path without .md).

    compendium/contents.md is a nested bullet list: a linked line is a page, an
    unlinked line is a group label, and two spaces of indent nest a line under
    the one above. With strict set, a page missing from either side stops the build.
    """
    cat = os.path.join(dest, "compendium")
    if not os.path.exists(os.path.join(cat, "contents.md")):
        present = [(t, f) for t, f in LEGACY_COMPENDIUMS if os.path.exists(os.path.join(cat, f))]
        return [f"- [{t}](compendium/{f})" for t, f in present], (present[0][1][:-3] if present else None)

    lines, listed, problems = [], [], []
    for line in open(os.path.join(cat, "contents.md"), encoding="utf-8"):
        m = re.match(r"( *)- (?:\[(.*)\]\((.*)\)|(.+))$", line.rstrip())
        if not m:
            continue
        indent, title, target, label = m.groups()
        if not target:
            lines.append(f"{indent}- [{label}]()")          # a group label, not a page
        elif os.path.exists(os.path.join(cat, target)):
            lines.append(f"{indent}- [{title}](compendium/{target})")
            listed.append(target)
        else:
            problems.append(f"compendium/contents.md lists {target}, but there is no such file")
    for folder, _, files in os.walk(cat):
        for name in files:
            page = os.path.relpath(os.path.join(folder, name), cat).replace(os.sep, "/")
            if name.endswith(".md") and page != "contents.md" and page not in listed:
                problems.append(f"compendium/{page} is not listed in compendium/contents.md, so it would not be published")
    for p in sorted(problems):
        print(("ERROR: " if strict else "warning: ") + p)
    if problems and strict:
        sys.exit(1)
    return lines, (listed[0][:-3] if listed else None)


def stage(label, tag=None):
    """Copies rules/ and compendium/ (from the working tree, or from a tag) into .build/<label>."""
    dest = os.path.join(STAGE, label)
    os.makedirs(dest)
    if tag is None:
        for d in ("rules", "compendium"):
            shutil.copytree(os.path.join(ROOT, d), os.path.join(dest, d))
    else:
        data = git("archive", tag, "rules", "compendium").stdout
        tarfile.open(fileobj=io.BytesIO(data)).extractall(dest)

    # SUMMARY.md: chapter order lives in rules/contents.md, and only there.
    summary = ["# Summary", ""]
    first = None
    for line in open(os.path.join(dest, "rules", "contents.md"), encoding="utf-8"):
        part = re.match(r"## (.*)", line)
        chapter = re.match(r"- \[(.*)\]\((.*)\)", line)
        if part:
            summary += ["", f"# {part.group(1)}"]
        elif chapter:
            title = re.sub(r"^Appendix [A-Z] · ", "", chapter.group(1))
            summary.append(f"- [{title}](rules/{chapter.group(2)})")
            first = first or chapter.group(2)[:-3]
    # Compendium order and grouping live in compendium/contents.md, and only there.
    compendium, first_compendium = compendium_summary(dest, strict=tag is None)
    summary += ["", "# Compendium"] + compendium
    open(os.path.join(dest, "SUMMARY.md"), "w", encoding="utf-8").write("\n".join(summary) + "\n")

    toml = open(os.path.join(SITE, "book.toml"), encoding="utf-8").read()
    open(os.path.join(dest, "book.toml"), "w", encoding="utf-8").write(toml.replace("{{version}}", label))
    os.makedirs(os.path.join(dest, "site"))
    shutil.copy(os.path.join(SITE, "style.css"), os.path.join(dest, "site", "style.css"))
    shutil.copytree(os.path.join(SITE, "fonts"), os.path.join(dest, "site", "fonts"))   # self-hosted font, used by style.css
    os.makedirs(os.path.join(dest, "theme"))                 # mdBook adds theme/head.hbs to every page's <head>
    shutil.copy(os.path.join(SITE, "head.hbs"), os.path.join(dest, "theme", "head.hbs"))
    return dest, first, first_compendium


def clean_url(url):
    """rules/bonds.html#strands -> rules/bonds#strands; compendium/bestiary/index.html -> compendium/bestiary/

    GitHub Pages serves bonds.html at /bonds and bestiary/index.html at /bestiary/.
    """
    clean = re.sub(r"(^|/)index\.html(?=$|[#?])", r"\1", url)
    clean = re.sub(r"\.html(?=$|[#?])", "", clean)
    if clean != url and (not clean or clean[0] in "#?"):
        clean = "./" + clean                 # a link to index.html in the same folder
    return clean


def strip_html_links(text):
    """Rewrites every relative href in a built page or script to its clean URL."""
    def fix(m):
        url = m.group(2)
        if re.match(r"(?:[a-z][a-z0-9+.-]*:|//)", url):
            return m.group(0)
        return m.group(1) + clean_url(url) + m.group(3)
    return re.sub(r'(href=\\?")([^"\\]*)(\\?")', fix, text)


# mdBook's sidebar script decides which entry is the current page. Two of its
# lines are replaced so that clean URLs work: (1) only /<version>/rules/ is
# treated as the first chapter, and (2) a sidebar link ending in "/" matches the
# landing page it points to. If a new mdBook version words these lines
# differently, the build stops here instead of quietly losing the highlight.
TOC_PATCHES = [
    ("&& path_to_root === ''\n",
     "&& current_page.endsWith('/rules/index.html')\n"),
    ("link.href.replace(/\\.html$/, '') === current_page.replace(/\\.html$/, '')",
     "link.href.replace(/\\.html$/, '').replace(/\\/$/, '/index') === current_page.replace(/\\.html$/, '')"),
]


def patch_toc(script):
    for old, new in TOC_PATCHES:
        if old not in script:
            sys.exit("ERROR: mdBook's sidebar script has changed; update TOC_PATCHES in site/build.py "
                     f"(expected to find: {old.strip()})")
        script = script.replace(old, new)
    return script


# Callout boxes ("> [!NOTE]" and friends) are titled by mdBook; these are renamed.
# Kinds not listed keep mdBook's title: Important, Warning, Caution.
CALLOUT_TITLES = {"Note": "Design Note", "Tip": "Example"}


def retitle(page, in_compendium, use_heading=True):
    """Set the browser tab title and the name in the top bar.

    Tab title: "<the page's own H1> | CrossCut" for a rules page, and
    "<H1> · Compendium | CrossCut" for a compendium page. mdBook would use the sidebar
    label, which can be shorter than the heading. A page with no H1 keeps its sidebar label.
    Top bar: "CrossCut" on rules pages, "CrossCut Compendium" on compendium pages.
    Returns the page and its tab title.
    """
    made = re.search(r"<title>(.*?) - ([^<]*)</title>", page, flags=re.S)
    if not made:
        return page, None
    label, book = made.groups()
    h1 = re.search(r"<main>.*?<h1[^>]*>(.*?)</h1>", page, flags=re.S)   # not the top bar's own <h1>
    heading = re.sub(r"<[^>]+>", "", h1.group(1)).strip() if h1 and use_heading else label
    title = f"{heading} · Compendium | {book}" if in_compendium else f"{heading} | {book}"
    page = page.replace(made.group(0), f"<title>{title}</title>", 1)
    if in_compendium:
        page = page.replace(f'<h1 class="menu-title">{book}</h1>',
                            f'<h1 class="menu-title">{book} Compendium</h1>', 1)
    return page, title


def build(label, tag, footer, local):
    src, first_chapter, first_compendium = stage(label, tag)
    out = os.path.join(OUT, label)
    subprocess.run(["mdbook", "build", src, "--dest-dir", out], check=True)
    os.remove(os.path.join(out, "book.toml"))

    shown = f"{label} (work in progress)" if tag is None else label
    visible = re.sub(r"<!--.*?-->\s*", "", footer, flags=re.S)   # comments in footer.html are notes, not content
    foot = '<footer class="site-footer">\n' + visible.replace("{{version}}", shown) + "</footer>\n"
    titles = {}   # tab title -> the pages that carry it
    for folder, _, files in os.walk(out):
        for name in files:
            path = os.path.join(folder, name)
            if name.endswith(".html"):
                page = open(path, encoding="utf-8").read()
                page = page.replace("</main>", foot + "</main>")
                where = os.path.relpath(path, out)
                page, title = retitle(page, where.split(os.sep)[0] == "compendium", use_heading=name != "404.html")
                if title and os.sep in where:   # the top-level pages are the 404 page and a forward
                    titles.setdefault(title, []).append(where)
                for old, new in CALLOUT_TITLES.items():
                    page = page.replace(f"</svg>{old}</p>", f"</svg>{new}</p>")
                if not local:
                    page = strip_html_links(page)
                open(path, "w", encoding="utf-8").write(page)
            elif not local and re.match(r"toc-.*\.js$", name):
                script = patch_toc(strip_html_links(open(path, encoding="utf-8").read()))
                open(path, "w", encoding="utf-8").write(script)
            elif not local and re.match(r"searchindex-.*\.js$", name):
                index = open(path, encoding="utf-8").read()   # search results link to the same clean URLs
                index = re.sub(r'"doc_urls":\[.*?\]',
                               lambda m: re.sub(r'"([^"]*)"', lambda u: '"' + clean_url(u.group(1)) + '"', m.group(0)),
                               index, count=1, flags=re.S)
                open(path, "w", encoding="utf-8").write(index)

    for title, pages in sorted(titles.items()):
        if len(pages) > 1:
            print(f"warning: {len(pages)} pages share the title \"{title}\": {', '.join(sorted(pages))}")

    # /<version>/rules/ shows the first chapter; /<version>/ and /<version>/compendium/ forward.
    shutil.copy(os.path.join(out, "rules", first_chapter + ".html"),
                os.path.join(out, "rules", "index.html"))
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(
        REDIRECT.format(to="rules/" + ("index.html" if local else "")))
    if first_compendium:
        to = first_compendium + ".html"
        open(os.path.join(out, "compendium", "index.html"), "w", encoding="utf-8").write(
            REDIRECT.format(to=to if local else clean_url(to)))
    pages = sum(n.endswith(".html") for _, _, fs in os.walk(out) for n in fs)
    print(f"built /{label}/  ({pages} pages{', from tag ' + tag if tag else ''})")


def main():
    local = "--local" in sys.argv[1:]
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.rmtree(STAGE, ignore_errors=True)
    footer = open(os.path.join(SITE, "footer.html"), encoding="utf-8").read()

    build(DEV, None, footer, local)
    tagged = releases()
    for label, tag in tagged:
        build(label, tag, footer, local)

    default = tagged[-1][0] if tagged else DEV
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
        REDIRECT.format(to=f"{'' if local else '/'}{default}/rules/" + ("index.html" if local else "")))
    shutil.copy(os.path.join(OUT, default, "404.html"), os.path.join(OUT, "404.html"))
    print(f"/ -> /{default}/rules/")


if __name__ == "__main__":
    main()
