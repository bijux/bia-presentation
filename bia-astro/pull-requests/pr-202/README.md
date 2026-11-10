# PR #202: Image-page layout boundaries

Standard, AI-gallery and spatial-omics image routes use BaseLayoutWithBreadcrumbs. Match that closing tag, close the content wrapper and remove nested body tags where present. These resolve three source parser failures; image data, scripts and destination behaviour are not redesigned.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/202).
- Status at the presentation review: **merged**.
- Current PDF pages: 14, 21.
- Reviewed source head: `368ab8bc9ae06273b78b7165ccae2a54d474c96a`.
- Merge commit: `b35e9ada1307a694bf55328c870a9a996e894bc0`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
