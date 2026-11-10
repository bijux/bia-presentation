# BIA-astro: speaking prompts

The first 12 PDF pages are the main talk. Stop there for discussion; pages 13–22 are the evidence appendix. Page numbers below are physical PDF pages. [Detailed PR background](pr-details.md) holds source and review specifics. This is a dated source snapshot, not a live application audit.

## 1. BIA website changes

Topic: `introduction`.

Frame the work through a visitor's experience: reaching study files, reading available metadata and using page controls. The talk selects examples from 23 merged PRs; all 23 appear in the reference record.

## 2. Three tasks for a visitor

Topic: `user-tasks`.

The categories organise the presentation. Template and page-setup fixes support the visible tasks; no performance improvement has been measured here.

## 3. One file action, two destinations

Topic: `file-access`.

The images show two supported study-page cases, not before and after. When both embedded file table and tree exist, Browse all files jumps within the page. Otherwise Browse HTTP opens the directory. Globus remains available.

## 4. Dataset heading and grouped records

Topic: `dataset-groups`.

The enlarged crop shows a dataset heading and expandable groups. It is a later local illustration, not a certified capture of the exact merge build. The final reviewed patch preserved repetition markers such as “as above” and zero counts; page 16 shows the intermediate review issue.

## 5. Show each field that is available

Topic: `available-metadata`.

A missing organism classification does not hide a supplied description or imaging method. The diagram shows an isolated rendering rule, not a newly populated submission.

## 6. Physical size and terminology

Topic: `dimension-and-term-display`.

Physical dimensions use two significant digits without changing source values, units or axis order. Recognised FBBI imaging-method identifiers become links to the Ontology Lookup Service (OLS). Say “term search” in the main explanation; the service name is useful if someone asks where the link goes. A lookup does not establish scientific validity.

## 7. A chosen filter stays selected

Topic: `selected-search-options`.

When another filter changes and a successful response omits the chosen option, its checkbox remains checked. The before/after crops come from a browser review using saved API responses. The absent bucket count remains unknown.

## 8. Keyboard navigation follows one clear action

Topic: `model-keyboard-navigation`.

The supplied screenshot records this comparison: a nested link and button produced two recorded Tab stops, while one styled anchor produced one. Label and destination remain. The recorded cases do not cover every browser or assistive technology.

## 9. Contact links name their destinations

Topic: `contact-and-news`.

The retained #190 capture shows the later labelled contact row. #186's icon row came earlier. Separately, #189 sorts news by editorial date, and #198 changes one mailing-list button style. Keep these scopes distinct.

## 10. Three causes, three focused repairs

Topic: `browser-setup`.

#205 guards optional controls that may be absent. #206 shares an existing Volume EM DataTable with its view-switch handler. #209 orders dependencies so jQuery loads before DataTables and setup.

## 11. Shared layout document boundaries

Topic: `document-ownership`.

The structural diagram uses BaseLayout as the example. Stylesheet links and the footer import descriptor live in the head. The descriptor names a body target after the BIA footer. The executing bottom-bar script follows that target in the body. The archived diff covers four layouts. Eight retained comparisons support checked appearance and links only, not site-wide equivalence.

## 12. What changed

Topic: `summary`.

End the main talk here. The appendix maps the exact conditions, source boundaries and all 23 merged PRs. Do not imply live-site verification or measured performance gains.

## 13. Evidence appendix

Topic: `reference-divider`.

The remaining pages are available for questions. Original screenshots, reviewed patches, heads and merge commits are retained under `pull-requests/`.

## 14. All 23 merged PRs

Topic: `pr-index`.

This index accounts for every contribution. The README maps each PR to physical PDF pages, while `pull-requests/inventory.json` links to the retained source record.

## 15. Conditions behind three actions

Topic: `access-conditions`.

#187 needs both embedded views for its in-page action. #188 removes persistent pressed appearance while keeping focus visible. #211 replaces a nested model control with one anchor.

## 16. The final grouping keeps repeated text

Topic: `grouping-review`.

The first screenshot is a baseline review attachment. The second is an intermediate proposal that omitted “as above”. The final patch restored that marker and preserved zero counts. Neither picture is a final merge-build screenshot.

## 17. Three distinct display rules

Topic: `metadata-rules`.

#191 formats physical dimensions, not pixel counts. #192 handles recognised, unknown and absent terms separately. #207 lets independently available fields and valid neighbouring AI dataset records remain visible.

## 18. Selection and signed numeric ranges

Topic: `numeric-ranges`.

#197 retains chosen options even if their buckets disappear from a successful response. Signed exponents such as `1e-7 - 2e-7` remain complete numeric tokens. Existing equality and URL forms continue to work. No backend search change is claimed.

## 19. Three changes, three scopes

Topic: `contact-scope`.

Final contact order is Email us, LinkedIn, Bluesky, GitHub. #189 uses entry ID to break editorial-date ties. #198 changes one homepage button, not every button.

## 20. Each browser repair has a separate cause

Topic: `setup-mechanisms`.

#205 guards an optional table and copy button. #206 shares the existing Volume EM table instance. #209 uses ordered deferred classic scripts in three layouts and the Volume EM route, preserving dependency URLs and versions.

## 21. Template repairs by source boundary

Topic: `template-boundaries`.

#200–204 address frontmatter, component, layout and gallery markup boundaries across named routes. #210 repairs shared document ownership. Its eight retained comparisons apply to #210 only.

## 22. Remove only unused source and styles

Topic: `active-source-rules`.

#212 removes unused bindings and helpers in seven files while retaining live calls and callback positions. #213 removes unused selectors in eight files while preserving active child, dynamic and grouped rules. Neither PR establishes a measured speedup.
