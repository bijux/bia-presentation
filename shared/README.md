# Presentation tools

The shared style and build tools keep the BIA presentations consistent. Each deck supplies its own preamble and PR sections.

- `style.tex`: regular-weight fonts, dark text, blue headings and clear panel boundaries.
- `build.sh`: build the assembled PDFs with isolated output directories.
- `preview.py`: compile a single PR section for review.
- `verify.py`: check the assembled PDFs against their source inventory.

Build an assembled deck from the repository root:

```sh
sh shared/build.sh bia-astro
```

Preview an available PR section:

```sh
python3 shared/preview.py bia-astro 186
```

The tools require XeLaTeX, latexmk, Beamer, fontspec, TikZ, tcolorbox, fancyvrb, booktabs and the Source Sans Pro, Fira Sans and Fira Mono fonts. PDF verification uses Poppler. Build products remain in the relevant deck's ignored `artifacts/` directory.

This is a local repository on `main`, with no remote configured. Git's default push action is disabled.
