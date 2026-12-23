# Fresco Script and Fresco · Open Source Manual

Source for the 0.1.0 visual manual PDF delivered at:

`../Fresco-FrescoScript-Manual-0.1.0.pdf`

Final build: **79 A4 pages**, about 25,900 words, 1.2 MB, with embedded Inter Tight and IBM Plex Mono fonts, PDF bookmarks from chapter and section headings, clickable links, 4 desktop screenshots, 14 numbered diagrams/figures plus tables, part dividers and a designed cover.

Built and checked with: WeasyPrint 70.0 CLI (rendering), `cat`/shell assembly, `pdfinfo`/`pdffonts` and poppler `pdftotext`/`pdftoppm` (page count, font embedding, text extraction and page renders), and ImageMagick `montage` for contact sheets. No Python scripts or Python tooling were authored or added.

## Layout

- `src/style.css`: print design for A4 pages, cover, part dividers, tables, diagrams, screenshots and code blocks. Uses the FMZBL Studio paper/ink/graphite/coral palette and the public Inter Tight and IBM Plex Mono fonts.
- `src/00-front.html`: cover, reader guide and contents.
- `src/01-overview.html` to `src/12-releases.html`: chapters in reading order, grouped into parts. Fragments include HTML sections only; `12-releases.html` closes the document.
- `assets/`: copied public marks, app screenshots and fonts (with OFL notices) from the public site and repositories.
- `build/manual.html`: generated concatenation used for rendering.

## Build

```sh
./build.sh
```

The script uses `cat` and the `weasyprint` CLI only. It resolves relative asset URLs against this directory with `--base-url`.

## Verification

```sh
pdfinfo ../Fresco-FrescoScript-Manual-0.1.0.pdf
pdftotext ../Fresco-FrescoScript-Manual-0.1.0.pdf - | wc -w
pdftoppm -png -r 80 -f 1 -l 12 ../Fresco-FrescoScript-Manual-0.1.0.pdf build/pages
```

Representative pages were rendered to PNG with `pdftoppm` and reviewed by eye in contact sheets and at full page size. Text extraction was checked for chapter coverage, orphan pages, short pages, stale release wording and em dashes (0 found). The final PDF has 79 pages including cover, reader guide, one-page contents, five part dividers, 14 chapters and a back cover. Every content page is filled; only intentional short pages are the cover, part dividers and back cover.

## Sources and website handbook note

Content is synthesized from the public repositories at the 0.1.0 release line:

- `~/code/fresco` (`README.md`, `CHANGELOG.md`, `docs/`, including `docs/handbook/`).
- `~/code/fresco-script` (`README.md`, `CHANGELOG.md`, `docs/`, `engine/`, `examples/`).
- `~/code/fmzbl.github.io` (public static pages, examples, fonts, app screenshots, `README.md`, `VERSION`).

Product documentation pages live under `docs/website/` in the Fresco and Fresco Script repositories. The Fresco repository also contains a long-form handbook source under `fresco/docs/handbook/` with Markdown chapters and a Pandoc 3 plus WeasyPrint `build.sh` that produces `Fresco-Scheduler.pdf`.
