# PR #212: Unused helpers and bindings

Seven files lose unused imports/functions/bindings. Internally used helpers are retained privately. Removing an unused DataTable result binding must retain the initialisation call. Removing a callback parameter must preserve positional meaning of remaining arguments. No measured speedup is claimed.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/212).
- Status at the presentation review: **merged**.
- Current PDF pages: 14, 22.
- Reviewed source head: `5d1f7c288ace1a8f814872036370522799c27975`.
- Merge commit: `09749bdc17896c7af4e27016aa4c926b9bf2b4d3`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
