# BIA-astro: speaking prompts

The first 12 pages are the main talk. Pause after the summary; reference pages are for questions. Page numbers here are physical PDF pages, not appendix counters.

[Detailed PR background](pr-details.md) retains longer source and review explanations. The presentation is a dated source snapshot, not a live application audit.

## 1. BIA website changes

Topic: `introduction`.

Present selected examples from 23 merged PRs. The reference pages and retained source record account for every contribution without making the talk a chronological list.

## 2. Three tasks connect these changes

Topic: `user-tasks`.

Use three user tasks to connect the work: reach files, understand metadata and use controls. Source repairs support these tasks; they are not a measured performance claim.

## 3. Reach the files from the study page

Topic: `file-access`.

These historical images show two supported cases, not before and after. With both embedded table and tree, Browse all files jumps within the page; otherwise Browse HTTP opens the directory. Globus remains available.

## 4. Dataset structure is visible at a glance

Topic: `dataset-groups`.

The dataset heading and expandable record groups make repeated structures easier to follow. This picture is a later local illustration, not a certified capture of the exact merge build. Repetition markers and zero counts survive in the final patch.

## 5. Missing taxonomy need not hide other fields

Topic: `available-metadata`.

A missing organism classification should not hide an available description or imaging method. Treat the diagram as an isolated rendering rule, not a newly populated or complete submission.

## 6. Make sizes and term links easier to interpret

Topic: `dimension-and-term-display`.

Physical dimensions use two significant digits without changing source values, units or axis order. Recognized FBBI identifiers open an OLS search; that is lookup, not scientific validation.

## 7. Search selections stay visible as filters change

Topic: `selected-search-options`.

The chosen numeric option remains selected when another filter changes and a successful response omits its bucket. The screenshots use saved API responses; unknown counts must not become invented zeros.

## 8. Keyboard navigation follows one clear action

Topic: `model-keyboard-navigation`.

The supplied comparison shows nested link/button navigation replaced by one styled anchor. Label and destination remain. Describe the recorded browser cases, not every assistive technology or browser.

## 9. Contact and update links are easier to recognise

Topic: `contact-and-news`.

#190 replaces the earlier compact icon row with labelled contact links. Separately, news sorts by editorial date and one mailing-list button inherits its square style. Keep these scopes distinct.

## 10. Page setup handles three problem cases

Topic: `browser-setup`.

Three separate causes: absent optional controls, an existing table instance outside the switch handler’s scope, and scripts loaded in the wrong order. The fixes preserve intended setup while addressing each failure path.

## 11. Shared layouts have clear responsibilities

Topic: `document-ownership`.

In this BaseLayout example, stylesheet links and the footer import link belong in the head. Masthead, page content, BIA footer, named injection target and execution script belong in the body. Eight retained comparisons support checked appearance and links, not site-wide equivalence.

## 12. Summary

Topic: `summary`.

Stop the main talk here. The reference pages retain precise conditions, source boundaries and all 23 PRs; no new live-site or performance guarantee is being made.

## 13. Evidence appendix

Topic: `reference-divider`.

Use supporting detail only when it answers a question. Original screenshots, reviewed patches, heads and merge commits remain under pull-requests/.

## 14. Where each merged PR appears

Topic: `pr-index`.

This index accounts for all 23 merged PRs. Individual historical walkthroughs remain available through shared/preview.py; they are not extra active talk pages.

## 15. Conditions behind the visible actions

Topic: `access-conditions`.

#187 needs both embedded views before using the in-page action. #188 removes the persistent pressed appearance while keeping a focus outline. #211 changes the nested model control to one anchor. These are distinct surfaces.

## 16. Grouping retained the repeated content

Topic: `grouping-review`.

The intermediate #196 proposal lost “as above”; final review restored it and preserved zero counts. Label the intermediate screenshot plainly so it cannot be mistaken for the delivered result.

## 17. Three narrow rendering rules

Topic: `metadata-rules`.

#191 formats physical dimensions only, not pixel counts. #192 handles recognized, unknown and absent terms separately. #207 allows independently available fields and valid neighbouring records to remain visible.

## 18. Selected numeric facets and signed ranges

Topic: `numeric-ranges`.

#197 retains selected successful form controls even when their buckets disappear. Signed exponent ranges such as 1e-7 - 2e-7 need complete numeric tokens; legacy equality and URL forms remain supported. No backend search change is claimed.

## 19. Small changes with different scopes

Topic: `contact-scope`.

Final contact order is Email us, LinkedIn, Bluesky, GitHub. News date ties use entry ID. #198’s final diff changes one mailing-list button, not a site-wide button redesign.

## 20. Three distinct repair mechanisms

Topic: `setup-mechanisms`.

#205 guards optional table and copy controls. #206 shares the existing Volume EM DataTable with its view-switch handler. #209 uses ordered deferred classic scripts in three layouts and the Volume EM route, retaining dependency URLs and versions.

## 21. Which templates were repaired

Topic: `template-boundaries`.

#200–204 fix frontmatter, component, layout and gallery markup boundaries across named routes. #210 repairs shared document ownership. Its eight retained comparisons apply to that PR only.

## 22. Keep active source and style rules

Topic: `active-source-rules`.

#212 removes unused bindings/helpers in seven files while keeping live initialization and callback positions. #213 removes unused selectors in eight files while preserving active dynamic, child and grouped rules. Neither establishes a measured speedup.
