# BIA RO-Crate validator: speaking prompts

The first 12 pages are the main talk. Pause after the summary; reference pages are for questions. Page numbers here are physical PDF pages, not appendix counters.

[Detailed PR background](pr-details.md) retains longer source and review explanations. The presentation is a dated source snapshot, not a live application audit.

## 1. BIA metadata and validation

Topic: `introduction`.

The talk follows one study. Its fields and links need shared meaning, and that meaning needs checking. Three original contributions are merged; #20 is still open. Give the contribution status at the end.

## 2. A crate connects files and metadata

Topic: `study-example`.

An RO-Crate is machine-readable metadata that describes data and related entities. Follow this illustrative study to a contributor, protocol and image. Crate data can be local or external, and a minimum crate can be metadata-only; this diagram is an illustrative fragment, not a minimum-content claim. [RO-Crate introduction](https://www.researchobject.org/ro-crate/specification/1.1/introduction.html) · [structure](https://www.researchobject.org/ro-crate/specification/1.1/structure.html).

## 3. Submission and development checks

Topic: `submission-and-development`.

The submission path reads crate files and metadata. The development path checks shared terms and rules. Slide 4 introduces the vocabulary as their shared dictionary. #21 adds this second check during development; it is not a public submission step.

## 4. A shared term needs a Python name

Topic: `term-declarations`.

Point to the term in the dictionary first, then its Python declaration. #18 adds the missing named declaration, not a new scientific concept. A lookup could warn before. The regression exercises the real file-list parser without inferring a unit.

## 5. A study date stays a date inside Python

Topic: `study-dates`.

In Python, publication date becomes a calendar date. JSON-mode output still writes an ISO string. Use the leap-day example to explain calendar validity; callers expecting Python strings must adapt.

## 6. A short summary introduces the protocol

Topic: `protocol-summary`.

The optional abstract gives a short introduction alongside the required name and full description. It maps to schema:abstract; it does not replace the description.

## 7. A context explains how to read a field

Topic: `reference-meaning`.

Start with an explicit `@id` object: it links the study to Alice. Then use a custom string-valued example. The context maps `author` to its shared term and `@type: @id` makes the string a link; omit that setting and the same string is literal text. The retained [standalone examples](../examples/README.md) reproduce this distinction. This is an illustrative semantic example, not a claimed production failure. [JSON-LD context](https://www.w3.org/TR/json-ld11/#the-context) · [type coercion](https://www.w3.org/TR/json-ld11/#type-coercion).

## 8. Rebuilding a context must keep its meaning

Topic: `context-preservation`.

If context generation drops `@type: @id`, the author string changes meaning. #20 preserves supported settings, uses the serialized field name, and reports conflicts. It remains in review. The detailed scope is in [PR background](pr-details.md).

## 9. The shared vocabulary also needs checks

Topic: `vocabulary-checks`.

Ask whether the definitions can be read, whether the rules use the supported form, whether they are consistent, and whether each named group could have members. #21 checks local BIA rules plus explicit external declarations. Technical tool scope is on backup page 18.

## 10. Two rules can make a group impossible

Topic: `impossible-category`.

Follow the arrows: a hypothetical red item must also be blue, retaining both labels, but the second rule bars the overlap. Thus no red item is possible. The overall rules can still be consistent if red is empty; checking named-group satisfiability catches the problem. This is a synthetic checker case, not a discovered data defect.

## 11. Incomplete is not passed

Topic: `checker-outcomes`.

A pass means all required checks completed and found no problem. A definition or rule problem and an incomplete tool run are distinct failures. Timeout, nonzero exit or an absent required report must fail. Available diagnostics depend on where execution stopped.

## 12. What is in place, and what remains open

Topic: `summary`.

Stop here for the main talk. #18, #19 and #21 are merged; revised #20 awaits approval. Credit François Sherwood for related #22.

## 13. Questions and supporting detail

Topic: `reference-divider`.

Use the following pages only for questions needing more detail. The contribution record and original source diffs are retained beside each PR.

## 14. What the voxel regression actually proves

Topic: `voxel-regression`.

The final #18 diff adds 17 declarations: two classes and 15 properties. The parser regression reads 1.25e-7, 2.50e-7 and 3.75e-7 from the first synthetic TSV row, with rtol=1e-12 and atol=0, and checks unchanged TSV bytes. It tests reading, not a complete read/write cycle.

## 15. Corrections from the related vocabulary review

Topic: `related-vocabulary-review`.

#18 review prompted a broader vocabulary check, implemented by François in #22. Explain Organization, rdfs:subClassOf and the CSVW identifier correction; final code uses schema:contentUrl and removes bia:uri. Do not present these as a demonstrated normal-submission failure.

## 16. What Python callers need to change

Topic: `caller-compatibility`.

Publication date is required; modification date is optional. Native date values differ from their JSON-mode strings. A timestamp with nonzero time cannot become a date without losing information; do not say every timestamp is rejected.

## 17. Why the website declaration uses text

Topic: `website-value-kind`.

A datatype property needs a datatype range. The range of literal-valued bia:website becomes xsd:string. Existing models still govern URL syntax; no new runtime URL validation is introduced.

## 18. What the development checker covers

Topic: `checker-scope`.

The checks cover RDF structure/literals, OWL 2 DL profile, consistency and named-class satisfiability. Tools are pinned, JDK 17 runs in CI, and unpinned imports are rejected. They do not establish all external semantics or scientific correctness.

## 19. The context uses the name written into JSON

Topic: `serialized-field-names`.

When Python target is serialized as destination, the generated context must explain destination. Excluded fields stay out, and conflicting definitions raise errors. This does not promise support for every custom serializer.

## 20. Which context settings are preserved

Topic: `supported-context-settings`.

Supported forms include reference coercions, reverse mappings, containers, prefixes and keyword mappings. ContextTerm is immutable. The plain-string ID fix overlaps #16; inherited custom-prefix/scheme collisions remain outside this diff.

## 21. Review scope, source revisions and status

Topic: `review-scope`.

The reviewer requested a context-only PR. Expanded declaration consistency, its report API and tests moved out of the net diff to BIOIM-572; existing declaration validation is unchanged. On 10 November, #20 remained OPEN with CHANGES_REQUESTED at 2a31e59e3e65f861a99f3ce905c866162e081ced; approval is pending.
