# PR #192: FBBI lookup links

Supported compact identifiers and OBO IRIs become FBBI-scoped OLS search URLs, preserving eight digits. Unknown values are escaped text; missing values create no empty row. Names and identifiers are separate arrays, not positionally paired. Rendering does not contact OLS or establish that a term exists. The slide crops the relevant row from an old study screenshot; unrelated old counts are not credited to this change.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/192).
- Status at the presentation review: **merged**.
- Current PDF pages: 6, 14, 17.
- Reviewed source head: `4311b1cf48ff504feaff4b9b315459f636d0a0cb`.
- Merge commit: `b8933ae7e7f69082b0c57513c5d088a14682a672`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [fbbi-study.png](screenshots/fbbi-study.png) — Historical local review capture; not a new live-site verification.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
