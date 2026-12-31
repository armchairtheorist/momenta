"# momenta" 

## The rules site

The rules publish automatically to GitHub Pages (workflow:
`.github/workflows/pages.yml`) at <https://momenta-rpg.com>:

- `/dev/` is the current state of `main`, rebuilt on every push.
- `/X.Y/` is a frozen copy of each release. To publish one, tag it and push
  the tag (`git tag -a v1.0 -m "Momenta 1.0" && git push origin v1.0`), then
  run the workflow once from the Actions tab (or wait for the next push to
  `main`).
- `/` forwards to the newest release (or to `/dev/` until there is one).

Pages live at `/<version>/core-rules/<chapter>` and
`/<version>/compendium/<section>/<page>`, matching the files in `core-rules/` and
`compendium/`. Chapter order comes from `core-rules/contents.md`; to add a
chapter, add the file and one line there. Compendium order and sidebar grouping
come from `compendium/contents.md` in the same way: a linked line is a page, an
unlinked line is a group label, and indenting a line nests it. Each compendium
folder's `index.md` is that section's landing page, at
`/<version>/compendium/<section>/`. The build stops if a compendium page is missing
from `compendium/contents.md`, or listed there without a file. The footer on every
page is `site/footer.html`.

To build locally, install [mdBook](https://github.com/rust-lang/mdBook/releases)
and run `python3 site/build.py --local`, then open `book/index.html`.
`book/<version>/print.html` is the whole book on one page, in reading order.
