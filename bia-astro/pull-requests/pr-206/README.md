# PR #206: Shared Volume EM table instance

The DataTable instance was declared inside DOMContentLoaded, while the view-switch handler needed it outside that scope. A shared outer binding allows the existing instance to be reused for column adjustment. Do not confuse this scope correction with the separate jQuery ordering correction in #209.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/206).
- Status at the presentation review: **merged**.
- Current PDF pages: 10, 14, 20.
- Reviewed source head: `a7188d17d32a8df17d2b9a425eea44951f8550da`.
- Merge commit: `12d1144c7e6898fe3bac9f1fc0b64ab1fa2cb5f3`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
