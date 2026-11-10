# PR #201: AI metadata template markup

Repair BenchmarkedDatasetPage, ModelPage, AI-ready-study and analysed-studies templates. Balance containers, remove stray prop punctuation and let layouts own body tags. The final diff also restores the deployment-preview wait to 180 seconds. Metadata values and filtering logic are retained.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/201).
- Status at the presentation review: **merged**.
- Current PDF pages: 14, 21.
- Reviewed source head: `b8de821baaa21e709ce899250244604a78224df6`.
- Merge commit: `70c92aefd4f70684b95cbdbc29e9e58c67c4abb2`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
