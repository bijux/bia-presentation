# PR #207: Missing biological metadata

The AI dataset component safely handles absent/non-array biological_entity, null entries and missing/non-array acquisition_process. Descriptions and imaging methods render independently from taxonomy. Keep valid neighbours and existing data; do not fabricate values. This is application rendering, not ontology reasoning.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/207).
- Status at the presentation review: **merged**.
- Current PDF pages: 5, 14, 17.
- Reviewed source head: `fb5ef2ca2f9e40cb8c69f849decbafa7a97ca50f`.
- Merge commit: `ab66207cba3ce829c750b3f1b5a889d972c046ad`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.
