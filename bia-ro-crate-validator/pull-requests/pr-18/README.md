# PR #18: fix(ontology): complete BIA namespace declarations

The Python term list did not fully declare concepts already present in the vocabulary. The final change declares 17 existing terms and checks voxel-size values through the real parser.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/bia-ro-crate-validator/pull/18).
- Status at the presentation review: **merged**.
- Current PDF pages: 2, 4, 12, 14, 15, 21.
- Reviewed source head: `84d60b2fa7be1d3499f9af3dd60896269b32277c`.
- Merge commit: `89b5b71fa4e821bcdeef55e8469d7aecef3dec44`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
