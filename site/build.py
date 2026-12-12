#!/usr/bin/env python3
"""Builds the Momenta rules site into ./book using mdBook.

    python3 site/build.py            build everything (what GitHub Pages publishes)
    python3 site/build.py --local    same, but keep ".html" in links so the
                                     result can be opened straight from disk

Layout of the published site:

    /                       redirects to the newest release, or to /dev/ if none
    /dev/                   the current state of the working tree (main)
    /<X.Y>/                 one frozen copy per release tag vX.Y
    /<version>/core-rules/<chapter>     chapter order comes from core-rules/contents.md
    /<version>/catalog/<catalog>

A release is any git tag named vX.Y (or vX.Y.Z) that contains
core-rules/contents.md. Tags older than this layout are skipped.
The footer on every page comes from site/footer.html.
"""
import io, os, re, shutil, subprocess, sys, tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "book")
STAGE = os.path.join(ROOT, ".build")
DEV = "dev"

# Sidebar label -> file in catalog/. Add a line here when a catalog is added.
CATALOGS = [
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
<title>Momenta</title>
<link rel="canonical" href="{to}">
<meta http-equiv="refresh" content="0; url={to}">
<script>location.replace("{to}" + location.hash);</script>
</head><body><p>Continue to <a href="{to}">the Momenta rules</a>.</p></body></html>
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
        if git("cat-file", "-e", f"{tag}:core-rules/contents.md").returncode != 0:
            continue
        found.append((tuple(int(n) for n in m.group(1).split(".")), m.group(1), tag))
    return [(label, tag) for _, label, tag in sorted(found)]


def stage(label, tag=None):
    """Copies core-rules/ and catalog/ (from the working tree, or from a tag) into .build/<label>."""
    dest = os.path.join(STAGE, label)
    os.makedirs(dest)
    if tag is None:
        for d in ("core-rules", "catalog"):
            shutil.copytree(os.path.join(ROOT, d), os.path.join(dest, d))
    else:
        data = git("archive", tag, "core-rules", "catalog").stdout
        tarfile.open(fileobj=io.BytesIO(data)).extractall(dest)

    # SUMMARY.md: chapter order lives in core-rules/contents.md, and only there.
    summary = ["# Summary", ""]
    first = None
    for line in open(os.path.join(dest, "core-rules", "contents.md"), encoding="utf-8"):
        part = re.match(r"## (.*)", line)
        chapter = re.match(r"- \[(.*)\]\((.*)\)", line)
        if part:
            summary += ["", f"# {part.group(1)}"]
        elif chapter:
            title = re.sub(r"^Appendix [A-Z] · ", "", chapter.group(1))
            summary.append(f"- [{title}](core-rules/{chapter.group(2)})")
            first = first or chapter.group(2)[:-3]
    summary += ["", "# Catalog"]
    present = [(t, f) for t, f in CATALOGS if os.path.exists(os.path.join(dest, "catalog", f))]
    summary += [f"- [{t}](catalog/{f})" for t, f in present]
    open(os.path.join(dest, "SUMMARY.md"), "w", encoding="utf-8").write("\n".join(summary) + "\n")

    toml = open(os.path.join(SITE, "book.toml"), encoding="utf-8").read()
    open(os.path.join(dest, "book.toml"), "w", encoding="utf-8").write(toml.replace("{{version}}", label))
    os.makedirs(os.path.join(dest, "site"))
    shutil.copy(os.path.join(SITE, "momenta.css"), os.path.join(dest, "site", "momenta.css"))
    return dest, first, (present[0][1][:-3] if present else None)


def strip_html_links(text):
    """core-rules/bonds.html#strands -> core-rules/bonds (GitHub Pages serves bonds.html at /bonds)."""
    def fix(m):
        url = m.group(2)
        if re.match(r"(?:[a-z][a-z0-9+.-]*:|//)", url):
            return m.group(0)
        return m.group(1) + re.sub(r"\.html(?=$|[#?])", "", url) + m.group(3)
    return re.sub(r'(href=\\?")([^"\\]*)(\\?")', fix, text)


def build(label, tag, footer, local):
    src, first_chapter, first_catalog = stage(label, tag)
    out = os.path.join(OUT, label)
    subprocess.run(["mdbook", "build", src, "--dest-dir", out], check=True)
    os.remove(os.path.join(out, "book.toml"))
    ext = ".html" if local else ""

    shown = f"{label} (work in progress)" if tag is None else label
    visible = re.sub(r"<!--.*?-->\s*", "", footer, flags=re.S)   # comments in footer.html are notes, not content
    foot = '<footer class="site-footer">\n' + visible.replace("{{version}}", shown) + "</footer>\n"
    for folder, _, files in os.walk(out):
        for name in files:
            path = os.path.join(folder, name)
            if name.endswith(".html"):
                page = open(path, encoding="utf-8").read()
                page = page.replace("</main>", foot + "</main>")
                if not local:
                    page = strip_html_links(page)
                open(path, "w", encoding="utf-8").write(page)
            elif not local and re.match(r"toc-.*\.js$", name):
                script = strip_html_links(open(path, encoding="utf-8").read())
                # let /<version>/core-rules/ (a copy of the first chapter) highlight it in the sidebar
                script = script.replace("&& path_to_root === ''\n", "\n")
                open(path, "w", encoding="utf-8").write(script)
            elif not local and re.match(r"searchindex-.*\.js$", name):
                index = open(path, encoding="utf-8").read()   # search results link to the same clean URLs
                index = re.sub(r'"doc_urls":\[.*?\]', lambda m: re.sub(r'\.html(?=[#"])', "", m.group(0)), index, count=1, flags=re.S)
                open(path, "w", encoding="utf-8").write(index)

    # /<version>/core-rules/ shows the first chapter; /<version>/ and /<version>/catalog/ forward.
    shutil.copy(os.path.join(out, "core-rules", first_chapter + ".html"),
                os.path.join(out, "core-rules", "index.html"))
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(
        REDIRECT.format(to="core-rules/" + ("index.html" if local else "")))
    if first_catalog:
        open(os.path.join(out, "catalog", "index.html"), "w", encoding="utf-8").write(
            REDIRECT.format(to=first_catalog + ext))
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
        REDIRECT.format(to=f"{'' if local else '/'}{default}/core-rules/" + ("index.html" if local else "")))
    shutil.copy(os.path.join(OUT, default, "404.html"), os.path.join(OUT, "404.html"))
    print(f"/ -> /{default}/core-rules/")


if __name__ == "__main__":
    main()
