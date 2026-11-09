# BIA RO-Crate validator

Three original merged contributions and one context-only contribution in review. Related PR #22, by François Sherwood, is included separately. The deck contains 18 slides.

[Open the presentation](../bia-ro-crate-validator.pdf) · [Presenter notes](notes/presenter-notes.md) · [Source history](history/README.md)

## Pull requests

The order below follows the talk. Each section explains the problem, the final change and any important scope decisions.

| PR | Subject | Slides | Status |
| --- | --- | --- | --- |
| [#18](pull-requests/pr-18/README.md) | fix(ontology): complete BIA namespace declarations | 4–5 | Merged |
| [#22](pull-requests/pr-22/README.md) | refactor(bia_ontology.ttl): Removed unused properties | 6 | Merged |
| [#19](pull-requests/pr-19/README.md) | feat(models)!: add study dates and protocol abstracts | 7–8–9 | Merged |
| [#21](pull-requests/pr-21/README.md) | test(ontology): enforce OWL profile and consistency checks | 10–11–12–13 | Merged |
| [#20](pull-requests/pr-20/README.md) | fix(jsonld)!: preserve context semantics | 14–15–16–17 | In review |

## Work with the slides

- [Deck and section order](source/deck.tex)
- [Shared style and build instructions](../shared/README.md)
- [Structured PR inventory](pull-requests/inventory.json)
- [Current PDF checks](verification/checks.json)

Screenshots and examples are retained review evidence. Their source and scope are documented beside the relevant PR.

The introduction explains RO-Crate, vocabulary and context before the PR sections. Synthetic examples are labelled, and vocabulary corrections are kept separate from demonstrated submission failures. The #18-to-#22 review connection and authorship are preserved.
