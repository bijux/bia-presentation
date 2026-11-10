# PR #20: fix(jsonld)!: preserve context semantics

Preserve supported JSON-LD context meanings when generating, parsing and merging contexts. The reviewer requested a split: expanded model-declaration consistency checks were removed from the final net diff and deferred to BIOIM-572.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/bia-ro-crate-validator/pull/20).
- Status at the presentation review: **in review**.
- Current PDF pages: 7, 8, 12, 19, 20, 21.
- Reviewed source head: `2a31e59e3e65f861a99f3ce905c866162e081ced`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
