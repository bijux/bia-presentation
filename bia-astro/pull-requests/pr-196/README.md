# PR #196: Grouped dataset metadata

Dataset headings and named metadata groups expose hierarchy; each record uses native disclosure controls. Overview descriptions, file counts, formats and voxel information remain visible. Slide 11 uses a later retained local study capture to illustrate the layout, not to certify an exact merged build. Slide 12 uses actual review attachments: the first is the baseline; the second is an intermediate proposal that lost repetition markers. The final diff restores (as above). Final safeguards also preserve zero counts, reject invalid cardinalities, escape metadata text without damaging scientific notation, and give viewer panes distinct IDs. A temporary 1,200-second preview wait in this historical diff was subsequently restored to 180 seconds by #201; it is not described as current policy.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/196).
- Status at the presentation review: **merged**.
- Current PDF pages: 4, 14, 16.
- Reviewed source head: `eb9ce0cc026db174bf2ab141c613a0dbd733f007`.
- Merge commit: `dd5d7a2a2c0b1f535e95a58e50a9b465313d8031`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [dataset-open.png](screenshots/dataset-open.png) — Baseline/intermediate proposal if a PR attachment; local study images illustrate layout or repetition markers. Read the per-PR presenter note for exact stage.
- [repeated-protocol.png](screenshots/repeated-protocol.png) — Baseline/intermediate proposal if a PR attachment; local study images illustrate layout or repetition markers. Read the per-PR presenter note for exact stage.
- [pr196-review-beta.png](screenshots/pr196-review-beta.png) — Baseline/intermediate proposal if a PR attachment; local study images illustrate layout or repetition markers. Read the per-PR presenter note for exact stage.
- [pr196-review-proposal.png](screenshots/pr196-review-proposal.png) — Baseline/intermediate proposal if a PR attachment; local study images illustrate layout or repetition markers. Read the per-PR presenter note for exact stage.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
