# PR #200: Astro component/frontmatter boundaries

The final source changes fix five parser errors across Citation, EMPIARHeader, SharedInterface, GalleryRoundImageCard and SearchInterface. Two interface files need closing frontmatter delimiters. Other edits balance component markup or remove orphan closers. The interface shown is illustrative. These are source repairs, not a visual redesign.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/200).
- Status at the presentation review: **merged**.
- Current PDF pages: 14, 21.
- Reviewed source head: `fc22d8da7afb3ac67530f8838f663c69c90b81de`.
- Merge commit: `460c90d49958802b985173611bef1098ee59f75b`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
