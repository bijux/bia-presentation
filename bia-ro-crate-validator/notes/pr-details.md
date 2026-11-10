# BIA RO-Crate validator: detailed PR background

The main slides are for the whole team. Explain the problem and example first; use the implementation detail below only when it helps answer a question. These notes follow the retained PR walkthrough, not the active main-talk page order.

## 1. Introduction

The talk covers three merged contributions and a context-only PR still in review. It also credits François Sherwood's related ontology review in #22. These changes concern different boundaries; they are not one replacement validator.

## 2. What a RO-Crate contains

An RO-Crate uses metadata to describe data and related entities. Data files may be local or linked. BIA metadata can describe studies, samples and protocols; a tabular file list can record per-image information. The validator reads these pieces together. This introduction deliberately leaves out ontology tooling and Python internals.

## 3. What vocabulary and context mean

A number needs a field meaning: `0.000000125` could mean many things until a column declaration identifies `voxelSizeX`. The vocabulary is the shared dictionary of concepts and relationships. A JSON-LD context connects short JSON keys to identifiers and supplies settings such as whether a value is a reference or literal text. The number is synthetic; no physical unit is inferred.

## 4. PR #18: declarations

Existing voxel-size and other ontology terms were missing from the Python `DefinedNamespace` declarations. A lookup could still form the URI, but emitted a warning. The final diff adds 17 declarations: two classes and 15 properties. This corrects the declaration gap; it does not create those ontology concepts. The earlier, larger proposal was revised after the separate ontology review in #22.

## 5. PR #18: a real parser regression

The regression adds `voxelSizeX`, `voxelSizeY` and `voxelSizeZ` columns to a copy of the typical crate's TSV and adds their corresponding column definitions to its JSON metadata. The first row uses `1.25e-7`, `2.50e-7` and `3.75e-7`. It checks property-to-column matching, parsed numeric values with relative tolerance `1e-12`, and unchanged input TSV bytes. The test demonstrates the reading path. A complete parse–write loop was suggested in review as a separate, larger work item; do not claim it was delivered here.

## 6. Related PR #22: review prompted further corrections

The #18 review explicitly says the term checks highlighted a need to review the ontology, and links the follow-up BIOIM-410. François Sherwood authored #22; do not credit its implementation as Bijan's own PR. The final #22 diff corrects `schema:Organisation` to `schema:Organization`, `owl:subClassOf` to `rdfs:subClassOf`, and the CSVW namespace spelling from HTTPS to its HTTP identifier. It also removes unused local properties in favour of established terms and identifier conventions. Its final Python diff adds `schema:contentUrl` and removes `bia:uri`; the earlier `downloadUrl` proposal was changed during review. The slide shows two concise identifier corrections and describes the broader scope briefly. These are verified vocabulary corrections, not proof of a failing normal BIA submission. #18's final declarations were aligned after this accepted work.

Sources: [#18 review](https://github.com/BioImage-Archive/bia-ro-crate-validator/pull/18#pullrequestreview-5533874638), [approval linking #22](https://github.com/BioImage-Archive/bia-ro-crate-validator/pull/18#pullrequestreview-5617656221), and [#22](https://github.com/BioImage-Archive/bia-ro-crate-validator/pull/22). Full diffs and review records are retained in `bia-ro-crate-validator/pull-requests/`.

## 7. PR #19: dates

A study publication date becomes a native Python date rather than a string annotation. A modification date is added as optional; publication date remains required. JSON-mode serialization still emits an ISO date string. This gives callers a date type and model-level calendar checking. It does not mean that no prior profile validation checked dates.

## 8. PR #19: protocol summaries

An optional abstract is added to the shared protocol model. Six families inherit it: Protocol, SpecimenImagingPreparationProtocol, ImageAcquisitionProtocol, AnnotationMethod, ImageAnalysisMethod and ImageCorrelationMethod. The plain-language table is an illustrative excerpt, not a full valid crate. Name and description remain required. The final mapping is `http://schema.org/abstract`; the DCMI wording in the earlier proposal is not the accepted mapping.

## 9. PR #19: caller compatibility

`2024-02-29` is a real leap day; `2024-02-30` is not. The timestamp example deliberately has a nonzero time. It cannot become a date without losing that information, so model validation rejects it. Do not broaden this to “all timestamps are rejected.” Python callers now handle date objects; JSON writing should use JSON-mode serialization. Existing profile checks still apply.

## 10. PR #21: checking the rulebook

The new checks validate the vocabulary during development and CI. They do not add another stage to the public submission pipeline. They check RDF structure and literal usage, the OWL 2 DL profile, consistency and whether named classes can have instances. Explain these as checks of the rules themselves before naming the tools.

## 11. PR #21: an impossible group

The red/blue-label story is a plain-language version of the subclass/disjointness regression: A is a subclass of B, but A and B are disjoint. No A instance can satisfy both requirements. The ontology may remain consistent if A is empty, so checking named-class satisfiability catches something an overall consistency check alone can miss. This is an illustrative test rule, not a discovered contradiction in an actual submitted dataset.

## 12. PR #21: failure is not success

An unexpected tool download, timeout, nonzero exit or incomplete required success reports must not produce a pass. Captured input and available reports/logs help explain failures. An early failure may not produce every success report. Implementation: checksum-pinned OWLAPI/HermiT tooling with JDK 17 in CI. The reasoner uses BIA's local axioms plus explicit external declarations; it does not import all external ontology semantics. Uncontrolled imports are rejected.

## 13. PR #21: the website declaration

The actual ontology correction changes the range of literal-valued `bia:website` from the Schema.org URL class to `xsd:string`. A literal-valued property needs a datatype range. The illustrative web address is written as text. URL syntax remains governed by the existing models; this PR does not add a new runtime URL checker. Do not credit the larger key/declaration changes mentioned in the stale early PR description.

## 14. PR #20: preserve a reference

The same JSON string can have different meanings depending on its context. With `@type: @id`, `urn:person:alice` is a node reference. If that setting is lost while a context is rebuilt, it is interpreted as literal text instead. The example isolates context expansion; it is not a complete BIA submission. It does not claim an observed production failure in a specific study.

## 15. PR #20: use the serialized name

A Python field called `target` may be written as `destination` through a serialization alias. Context generation must use `destination` when aliases are enabled, otherwise it explains a key the output does not contain. Excluded fields stay out; conflicts raise an error. This is an illustrative focused-test case, not proof that all custom serializers are supported.

## 16. PR #20: preserve supported settings

The focused implementation preserves supported reference coercion, reverse direction, containers, prefixes and keyword mappings. Conflicting or unrepresentable definitions raise errors rather than silently discarding settings. `ContextTerm` is immutable: construct a new term rather than mutating it. A complete lossless read–write loop and arbitrary JSON-LD support are not claimed. An inherited custom-prefix/scheme collision found in local review is outside this diff, so do not claim universal context safety.

## 17. PR #20: the agreed split

The reviewer asked to separate model-declaration consistency from the more immediately useful context work. The published revision retains context changes, including the plain-string ID correction also proposed in #16. The expanded report API, implementation and tests for model consistency were removed from the net diff and deferred to BIOIM-572. Existing declaration validation is unchanged. #20 remains open at `2a31e59e3e65f861a99f3ce905c866162e081ced`; final approval is still pending. Passing checks do not mean it is merged.

## 18. Summary

Return to the four distinct effects: declared terms, dates and summaries, vocabulary checks, and supported context preservation. Three original contributions are merged; the context work is in review. #22 is related merged work by François, shown because the #18 review prompted it.
