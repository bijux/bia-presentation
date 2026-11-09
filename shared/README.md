# BIA team presentations

A local presentation library for explaining our BIA contributions to the team.

The two finished PDFs are at the repository root:

- [BIA-astro](../bia-astro.pdf): 23 merged PRs, in 28 slides.
- [BIA RO-Crate validator](../bia-ro-crate-validator.pdf): three original merged contributions, context work in review, and the related vocabulary review in #22, in 18 slides.

## Find the material

Each presentation has the same layout:

- `source/` contains the deck's introduction, closing page and ordered list of PR sections.
- `pull-requests/` contains the inventory and one directory per PR. Each has a short explanation, editable slides, the final reviewed diff and its upstream commit list. Relevant screenshots live beside their PR.
- `notes/` contains explanations and qualifications for the presenter.
- `history/` records upstream revisions and retains earlier presentation editions.
- `verification/` contains source inventories, screenshot provenance and checks of the current PDF.
- `artifacts/` holds local build products and previews. It is ignored by Git.

[Browse BIA-astro](../bia-astro/README.md) or [browse the validator](../bia-ro-crate-validator/README.md).

## Edit and build

Edit the relevant PR's `slides.tex` to change its presentation pages. Change `style.tex` in this directory to adjust both decks together. The type uses regular-weight Fira Sans headings and Source Sans Pro body text, with dark text, clear blue accents and visible panel boundaries.

From the repository root:

```sh
sh shared/build.sh all
python3 shared/verify.py --history
```

You can also build one deck:

```sh
sh shared/build.sh bia-astro
sh shared/build.sh bia-ro-crate-validator
```

To preview a single PR without changing the root PDFs:

```sh
python3 shared/preview.py bia-astro 186
```

The two builds run independently and keep their logs under their own `artifacts/build/` directories. Compilation uses local files; it does not fetch website assets or change either application repository.

Requirements: XeLaTeX, latexmk, Beamer, fontspec, TikZ, tcolorbox, fancyvrb, booktabs, Source Sans Pro, Fira Sans and Fira Mono. Verification also uses Poppler's `pdfinfo`, `pdftotext` and `pdffonts`.

## Understand the history

There are 27 primary presentation additions: 23 BIA-astro PRs, three merged validator contributions and validator PR #20 in review. Setup and integration have their own commits. The per-deck history records the local commit that first adds each presentation.

The source inventory covers the PRs presented here: 89 unique upstream commits for BIA-astro and 28 for the validator. Shared commits are recorded once, with all relevant PRs linked. Each primary PR presentation is added in one local commit, using `Upstream-PR` and `Upstream-Head` trailers. The source hashes remain in the per-PR records. Related validator PR #22 accompanies the #18 presentation commit.

PR explanations describe the final reviewed scope. Individual source records retain intermediate decisions, fixes and merges. For example, #20's earlier model-consistency work was removed from its final diff, and #198's final change affects one mailing-list button. Those distinctions remain in the notes and PR descriptions.

The related validator PR #22 is credited to François Sherwood. PR #20 remains marked as in review at the captured source head.

## Local privacy

This repository is on `main`, with no remote configured. Git's default push action is disabled locally. No GitHub repository has been created and nothing has been pushed.
