# PR #210: Shared document boundaries

BaseLayout, EMPIARLayout, MinimalLayout and ProjectsLayout place masthead/footer infrastructure inside body, and styles/resource links in head. The EMBL footer loader uses an explicit body target class rather than self so its injected content follows the BIA footer. This is a DOM ownership repair, not new footer content. The supplied screenshot is included on slide 25. Its phrase shared styles + footer loader means the footer import descriptor moves into head; the executing script is inside body. Eight retained layout/viewport pairs support the limited appearance comparison, not a live deployment claim.

## Source and scope

- [Read the PR](https://github.com/BioImage-Archive/BIA-astro/pull/210).
- Status at the presentation review: **merged**.
- Current PDF pages: 11, 14, 21.
- Reviewed source head: `09bf74f48a994643f961f25530c81e54aa2de848`.
- Merge commit: `0c187d4a759f232f67c9766741cffd8cadb6cc6d`.

The slides describe the final reviewed diff. Intermediate commits and review images are historical evidence; they are not separate claims about the delivered behaviour.

## Files

- `slides.tex`: retained walkthrough pages for individual previews. Active pages are in `../../source/talk.tex` and `../../source/reference.tex`.
- `source.json`: the archived PR description, final changed files and patches.
- `upstream-commits.json`: complete commit messages, authors, parents and source links for this PR.

## Screenshots

- [document-boundaries.png](screenshots/document-boundaries.png) — User-supplied explanatory comparison. Screen text checked against archived merged diff; see presenter notes for qualifications.

[Image sources and checksums](screenshots/provenance.json) preserve the original capture information.
