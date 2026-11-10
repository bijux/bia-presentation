# PR #189: News ordered newest first

The editorial D Month YYYY format is validated against real calendar dates. Sorting returns a new array, with entry ID as a deterministic tie-break. The first slide is the first sorted record. Review captures show an old catalogue; do not call that article the newest today. Autoplay and manual navigation are retained.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/189).
- Status at the presentation review: **merged**.
- Current PDF pages: 9, 14, 19.
- Reviewed source head: `70c01a40ae9100e0633e5499f55b6098196c6df3`.
- Merge commit: `9ab5aaadb4acacfbc8022b6d97991782ef722600`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [news-before.png](screenshots/news-before.png) — Historical local review capture; not a new live-site verification.
- [news-after.png](screenshots/news-after.png) — Historical local review capture; not a new live-site verification.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
