# PR #203: Gallery markup ownership

GalleryCollection drops an orphan body closer; TomogramCard drops a link closer whose opening link is commented out; Volume EM drops nested body tags and an extra control-container closer. Existing cards, controls and content remain.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/203).
- Status at the presentation review: **merged**.
- Current PDF pages: 14, 21.
- Reviewed source head: `413980913fb66844b6f7a44fb407a28fcd46aa54`.
- Merge commit: `73db427007716f0a7655c4325354d2133e91425f`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
