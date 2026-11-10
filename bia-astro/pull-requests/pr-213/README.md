# PR #213: Unused component selectors

Remove unused selectors in eight files after considering child and dynamic markup. Preserve active members of grouped selectors, such as physical-size and image-size when voxel-size is unused. This is a maintenance change; no redesign or measured performance gain is claimed.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/213).
- Status at the presentation review: **merged**.
- Current PDF pages: 14, 22.
- Reviewed source head: `f97d381d5fced22ffbd926d3876376b3f8c98330`.
- Merge commit: `4f9dc0564b0356f6d79f0711fc1fec97fd06c3e7`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
