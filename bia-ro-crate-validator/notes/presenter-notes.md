# BIA RO-Crate validator: speaking prompts

The first 12 pages are the main talk. Pause after the summary; reference pages are for questions. Page numbers here are physical PDF pages, not appendix counters.

[Detailed PR background](pr-details.md) retains longer source and review explanations. The presentation is a dated source snapshot, not a live application audit.

## 1. BIA metadata and validation

Topic: `introduction`.

Explain the four separate effects: named terms, model values, context meaning and development checks. Three original contributions are merged; #20 is still open.

## 2. One study connects its descriptions

Topic: `study-example`.

A crate describes files and related records. Follow this illustrative study to Alice, its protocol and an image-list row; the @id object is an explicit reference, not plain text. This excerpt is not a complete crate.

## 3. Submission and development are different checks

Topic: `submission-and-development`.

The upper lane reads and validates submissions. The lower lane checks the vocabulary during development: #21 adds that second kind of check, not a new public submission stage.

## 4. Python and the vocabulary need the same term names

Topic: `term-declarations`.

The vocabulary already contained these terms; the Python declaration list was incomplete. A lookup could warn even when it formed the right identifier. The regression exercises the real file-list parser without inferring a unit.

## 5. A study date stays a date inside Python

Topic: `study-dates`.

In Python, publication date becomes a calendar date. JSON-mode output still writes an ISO string. Use the leap-day example to explain calendar validity; callers expecting Python strings must adapt.

## 6. A short summary can sit beside the full protocol

Topic: `protocol-summary`.

The optional abstract gives a short introduction alongside the required name and full description. It maps to schema:abstract; it does not replace the description.

## 7. The same text can be a link or a literal

Topic: `reference-meaning`.

Now change to a custom string-valued author example. Its context determines whether the string links to Alice or stays literal text. Standalone examples under examples/ reproduce that distinction; no production study failure is claimed.

## 8. Rebuilding metadata should keep the link

Topic: `context-preservation`.

Rebuilding a supported context must preserve reference coercion and use the serialized field name. Conflicts should be reported instead of silently changing meaning; this is progress toward read/write preservation, not a universal lossless round trip.

## 9. The vocabulary itself needs checks

Topic: `vocabulary-checks`.

Explain the three questions before tool names: can the vocabulary be read, does it use the supported rule format, and can its rules and named groups be satisfied? Only local rules and explicit external declarations are in scope.

## 10. Two rules can make a group impossible

Topic: `impossible-category`.

If every red item must also be blue, but no item can have both labels, red has no possible members. The overall rules can still be consistent with an empty red group; that is why checking named groups matters.

## 11. An unfinished check must not look successful

Topic: `checker-outcomes`.

A completed pass, a discovered problem and a tool failure are different outcomes. Timeout, nonzero exit or absent required reports must fail; available diagnostics depend on where execution stopped.

## 12. What is in place, and what remains open

Topic: `summary`.

Stop here for the main talk. #18, #19 and #21 are merged; revised #20 awaits approval. Credit François Sherwood for related #22.

## 13. Questions and supporting detail

Topic: `reference-divider`.

Use the following pages only for questions needing more detail. The contribution record and original source diffs are retained beside each PR.

## 14. What the voxel regression actually proves

Topic: `voxel-regression`.

The final #18 diff adds 17 declarations: two classes and 15 properties. The parser regression reads 1.25e-7, 2.50e-7 and 3.75e-7 from the first synthetic TSV row, with rtol=1e-12 and atol=0, and checks unchanged TSV bytes. It tests reading, not a complete read/write cycle.

## 15. Vocabulary corrections from the related review

Topic: `related-vocabulary-review`.

#18 review prompted a broader vocabulary check, implemented by François in #22. Explain Organization, rdfs:subClassOf and the CSVW identifier correction; final code uses schema:contentUrl and removes bia:uri. Do not present these as a demonstrated normal-submission failure.

## 16. What Python callers need to change

Topic: `caller-compatibility`.

Publication date is required; modification date is optional. Native date values differ from their JSON-mode strings. A timestamp with nonzero time cannot become a date without losing information; do not say every timestamp is rejected.

## 17. Why the website declaration uses text

Topic: `website-value-kind`.

A datatype property needs a datatype range. The range of literal-valued bia:website becomes xsd:string. Existing models still govern URL syntax; no new runtime URL validation is introduced.

## 18. What the ontology checker checks and records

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
