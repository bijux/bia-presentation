# PR #197: Numeric facet state and ranges

Selected numeric options must stay available as successful form controls even when a successful API response omits their bucket. An unknown count remains unknown. API order and supported legacy equality/URL forms are preserved. A complete numeric-token parser handles signed and exponent endpoints. The illustrative interval 1e-7 - 2e-7 is supported by the merged parser; it is not a measurement. Screenshots are retained browser checks using saved API responses. No backend change.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/197).
- Status at the presentation review: **merged**.
- Current PDF pages: 7, 14, 18.
- Reviewed source head: `b0bf1531dbe465a7d27bd3c97be0ed31b36b81b1`.
- Merge commit: `90efa2a9c338392c530504a879bfdde326efd344`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [facet-before.png](screenshots/facet-before.png) — Historical local review capture; not a new live-site verification.
- [facet-after.png](screenshots/facet-after.png) — Historical local review capture; not a new live-site verification.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
