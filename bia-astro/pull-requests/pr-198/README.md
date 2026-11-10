# PR #198: Square mailing-list button

The final application diff removes one inline border-radius override in News.astro. The screenshot attached to review shows the original rounded button. Broad button inventories in earlier discussion were not shipped in this PR. The link destination, colour, size and shadow remain.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/198).
- Status at the presentation review: **merged**.
- Current PDF pages: 9, 14, 19.
- Reviewed source head: `2654ecb6e35950317e47b136ce943d88591daa86`.
- Merge commit: `f53280694fb84065e76b1efec090682670c1c9d5`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [mailing-button-before.png](screenshots/mailing-button-before.png) — Historical local review capture; not a new live-site verification.
- [mailing-button-after.png](screenshots/mailing-button-after.png) — Historical local review capture; not a new live-site verification.
- [pr198-review-mailing-button.png](screenshots/pr198-review-mailing-button.png) — Retained review capture.
- [pr198-author-button-summary.png](screenshots/pr198-author-button-summary.png) — Excluded: broad inventory exceeds final one-button scope.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
