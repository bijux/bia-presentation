# BIA RO-Crate validator

Three original merged contributions and context PR #20 awaiting approval. François Sherwood’s related PR #22 is credited separately. The deck has 12 main slides, a divider and eight reference pages (21 PDF pages).

[Presentation](../bia-ro-crate-validator.pdf) · [Speaking prompts](notes/presenter-notes.md) · [Detailed PR background](notes/pr-details.md) · [History](history/README.md)

## Contribution record

Numbers below are physical PDF pages; the appendix has its own displayed counter.

| PR | Subject | Main pages | Reference pages | Status |
| --- | --- | --- | --- | --- |
| [#18](pull-requests/pr-18/README.md) | fix(ontology): complete BIA namespace declarations | 2, 4, 12 | 14, 15, 21 | Merged |
| [#22](pull-requests/pr-22/README.md) | refactor(bia_ontology.ttl): Removed unused properties | 12 | 15, 21 | Merged |
| [#19](pull-requests/pr-19/README.md) | feat(models)!: add study dates and protocol abstracts | 5, 6, 12 | 16, 21 | Merged |
| [#21](pull-requests/pr-21/README.md) | test(ontology): enforce OWL profile and consistency checks | 3, 9, 10, 11, 12 | 17, 18, 21 | Merged |
| [#20](pull-requests/pr-20/README.md) | fix(jsonld)!: preserve context semantics | 7, 8, 12 | 19, 20, 21 | Open; approval pending |

## Sources and verification

Edit [the main talk](source/talk.tex) or [reference pages](source/reference.tex). The [slide map](verification/slide-map.json) gives stable topic identifiers; the [PR inventory](pull-requests/inventory.json) connects them to retained diffs, screenshots and upstream heads. [Build instructions](../shared/README.md) explain receipts and previews.

Original per-PR `slides.tex` files preserve the earlier walkthrough for individual previews. They are not included in the active deck. Historical source and screenshots remain unchanged.

The source snapshot is 9 November 2026. A read-only refresh on 10 November confirmed #20 remains open at `2a31e59e3e65f861a99f3ce905c866162e081ced`, with `CHANGES_REQUESTED` and no merge date. The revised scope awaits approval. [Small JSON-LD examples](examples/README.md) explain link/text meaning independently of application tests.
