# PR #188: Study-action focus state

Persistent focus previously looked like a permanently depressed control. The fix separates focus from pressed geometry while keeping a visible keyboard outline. Navigation becomes one styled anchor; citation still activates its dialog. The change is scoped to study actions.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/188).
- Status at the presentation review: **merged**.
- Current PDF pages: 14, 15.
- Reviewed source head: `48adc3de068069ad87c6f8557b1caf5e2e585236`.
- Merge commit: `7b72b80b280f0930dc4a295dcee912e8d11b3002`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [keyboard-focus.png](screenshots/keyboard-focus.png) — Historical local review capture; not a new live-site verification.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
