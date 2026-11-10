# BIA team presentations

Two short team talks, with reference pages for the full contribution record:

- [BIA-astro](../bia-astro.pdf): 12 main slides, a divider and nine reference pages; 23 merged PRs.
- [BIA RO-Crate validator](../bia-ro-crate-validator.pdf): 12 main slides, a divider and eight reference pages; three original merged contributions and context PR #20 awaiting approval. Related PR #22 is credited to François Sherwood.

[Browse Astro](../bia-astro/README.md) · [Browse the validator](../bia-ro-crate-validator/README.md) · [Presentation guide](presentation-guide.md) · [Rehearsal plan](presenter-plan.md)

## Find and edit the material

Each deck has the same structure:

- `source/talk.tex`: the active main talk.
- `source/reference.tex`: supporting detail and its divider.
- `source/preamble.tex` and `source/deck.tex`: metadata and assembly.
- `pull-requests/`: PR inventory, final reviewed diffs, upstream commits and unchanged historical screenshots. The per-PR `slides.tex` files retain the earlier walkthrough for individual previews; editing those does **not** change the active talk.
- `notes/`: short speaking prompts and detailed PR background.
- `history/`: original first-addition commits and earlier editions.
- `verification/`: current PDF receipts, slide maps and recorded evidence.
- `artifacts/`: ignored local build products, tests and previews.

Shared typography is in `style.tex`. Regular Fira Sans headings, Source Sans Pro body text and restrained blue/amber panels give the talks a common appearance. Exact font files and their licences are bundled under [fonts/](fonts/README.md).

## Build and verify

From the repository root:

```sh
sh shared/build.sh all
python3 shared/verify.py --history
```

The decks build concurrently with separate outputs. To build one, replace `all` with its directory name. Requirements: Python 3.10+, XeLaTeX, latexmk, Beamer, fontspec, TikZ, tcolorbox, fancyvrb, booktabs and Poppler (`pdfinfo`, `pdftotext`, `pdffonts`). Font installation is unnecessary. Compilation uses local assets without fetching website content.

A successful build records included local source, images, bundled fonts and the output hash in `verification/build-receipt.json`. Used historical files are included too; reusable input under ignored `artifacts/` is rejected because it would be absent from a clean source export. The generated entry point for an individual PR preview is the explicit exception. Verification rejects a changed included input or PDF. A failed build leaves the last successful PDF and receipt in place. Input hashes identify an edited tree more precisely than its last Git commit. Source-only exports do not inherit an enclosing checkout’s revision. System TeX packages are identified by tool versions, not a hermetic toolchain lock.

Normal verification works in a source export without Git or previous build logs:

```sh
python3 shared/verify.py
python3 -m unittest discover -s shared/tests -v
```

`--history` additionally checks the original Git commit ledger. Tests cover stale sources, images, fonts and PDFs, failed builds, publication rollback and source exports inside another checkout. Text bounds and font embedding are checked automatically; card overflow, image readability and diagram meaning still require rendered review.

To preview retained walkthrough pages without replacing a root PDF:

```sh
python3 shared/preview.py bia-astro 186
```

## History and privacy

The 27 original PR additions remain separate commits: 23 Astro, three merged validator contributions and pending validator #20. Their source trailers and first-addition ledger remain intact. Related #22 accompanies #18 rather than being attributed as another original contribution. Setup, build safeguards and presentation revisions have separate commits.

Inventories retain 89 unique upstream commits for Astro and 28 for the validator. Intermediate decisions remain evidence, but the talks describe final reviewed scope. Source snapshots are dated; a presentation build does not certify current upstream state or run application tests.

This library is published only to the private `bijux/bijan-presentation` repository. Keep it private: screenshots and review records are retained for team use. Git's default push action is disabled locally; authorized publication names the destination and branch explicitly. The visible root contains only the two deck directories, `shared/` and the two PDFs.
