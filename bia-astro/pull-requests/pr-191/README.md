# PR #191: Scientific physical dimensions

The physical-size and voxel-size helpers use Number(value).toExponential(1), giving two significant digits directly from the input. The example comes from retained S-BIAD1154 browser-before/browser-after records. Pixel dimensions, channel/time counts, axis ordering, units, Unknown and numeric-one omission remain. Gallery-specific formatters were outside the final change.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/191).
- Status at the presentation review: **merged**.
- Current PDF pages: 6, 14, 17.
- Reviewed source head: `559fd1e41911de9498cc4fb9a8a8680141f6016d`.
- Merge commit: `e03b7092efe5ddce45df912f6962feba521c4d38`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [dimensions-before.png](screenshots/dimensions-before.png) — Historical local review capture; not a new live-site verification.
- [dimensions-after.png](screenshots/dimensions-after.png) — Historical local review capture; not a new live-site verification.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
