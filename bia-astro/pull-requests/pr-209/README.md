# PR #209: Ordered table dependencies

Three shared layouts and the Volume EM route load jQuery before DataTables using ordered deferred classic scripts. Existing DOMContentLoaded initialisation remains. Resource URLs and dependency versions do not change in this PR.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/209).
- Status at the presentation review: **merged**.
- Current PDF pages: 10, 14, 20.
- Reviewed source head: `25a63888cee7d51ae460d1e09c8c0588c76b3be0`.
- Merge commit: `8e44b327d5b87137901b538e110a9ce9362c5aff`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
