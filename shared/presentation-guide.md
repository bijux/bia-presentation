# Presentation guide

## Teaching order

Start with the person's problem, state the change and show one concrete example. Introduce a technical term when it helps explain that example. Give a plain-language meaning before its formal name needs to do work.

For the validator, introduce the study, contributor, protocol and image record before explaining contexts or development checks. Show an explicit `@id` reference first. The later string-valued author example uses a custom context to isolate link-versus-text meaning; it is not a complete submission or a claimed production failure. Keep development checks separate from incoming-submission validation.

For Astro, follow files, metadata and interface controls. Show the visible effect before the source mechanism. Captions distinguish supported cases, historical browser captures, intermediate proposals and later local illustrations. A recorded keyboard comparison does not establish every browser's behaviour. The layout diagram places the import link in the head and the named target and executing script in the body.

Each main talk currently has 12 slides. That is an editorial choice, not a verifier restriction. The summary ends the main talk; supporting pages answer questions. Detailed PR notes carry the implementation discussion.

## Type and page system

The canvas is **160 × 90 mm**. Coordinates in the native `canvas` environment start at the top left. Use the bundled typefaces, which are recorded in `fonts/manifest.json`.

| Element | Typeface and size | Use |
| --- | --- | --- |
| Slide title | Fira Sans Regular, 19/22 pt | One understandable claim or question; prefer one line. |
| Lead | Source Sans Pro, 15/18 pt | One short sentence or a prominent comparison value. |
| Body | Source Sans Pro, 11.8/14.4 pt | Essential explanation and diagram labels. |
| Secondary text | Source Sans Pro, 10/12 pt | Scope or a short caption. |
| Label | Source Sans Pro, 9.2/11 pt | A short category or stage label, not the main explanation. |
| Code | Fira Mono at the surrounding text scale | Exact field names or short fragments only. |
| Footer | Source Sans Pro, 6.7/8 pt | Source links and counters, not required reading during the talk. |

Titles begin at y=12 mm; content normally begins at y=29–33 mm. Aim to finish all content by y=78 mm, before the footer rule at y=81 mm. Starting a paragraph inside that region does not guarantee that its final line fits. Read the rendered page.

Retain the white background, dark ink and restrained blue. Amber marks open work. Diagram colours always have text labels, so meaning does not depend on colour alone. Use regular weight by default; semibold should identify a short label or a decisive difference.

Do not shrink essential text to solve an overflow. Shorten the sentence, widen the column, give the diagram more space, or move detail to the appendix. A title that wraps into the body area should be rewritten.

## Reusable layouts

The active sources contain small, editable examples of each layout. Copy the structure of a relevant frame rather than an entire slide's unrelated content.

| Need | Layout | Example subject ID |
| --- | --- | --- |
| Introduce an idea | Short lead, white space, one supporting sentence | Either deck: `introduction` |
| Show related objects | Labelled nodes and meaningful arrows | Validator: `study-example` |
| Compare two responsibilities | Two labelled rows with a thin divider | Validator: `submission-and-development` |
| Compare values or interpretations | Aligned values with a short explanation | Validator: `reference-meaning`; Astro: `dimension-and-term-display` |
| Show a visible UI change | Large faithful crop plus one short stage caption | Astro: `file-access`, `dataset-groups`, `contact-and-news` |
| Explain independent rendering rules | Aligned field/value rows with the outcome nearby | Astro: `available-metadata` |
| Show interaction steps | Supplied screenshot of the recorded path | Astro: `model-keyboard-navigation` |
| Explain ownership or placement | Explicit structural boundary and labelled elements | Astro: `document-ownership` |
| Distinguish outcomes | Three labelled state panels | Validator: `checker-outcomes` |

Shared primitives are in `style.tex`: `\Body`, `\Lead`, `\Small`, `\Label`, `\Rule`, `\Card`, `\Arrow` and `\Picture`. `\SlideMeta` supplies the subject destination, section, title, status and source footer. Cards have a 3 mm inset; their height must allow the text and comfortable bottom padding.

Boxes should represent an object, state or useful boundary. Do not wrap every paragraph in a panel. A flat comparison or a well-placed sentence often needs no enclosing shape. Arrows mean an actual relationship, transformation or sequence; do not add them only to decorate a row.

## Screenshots and diagrams

Keep the original screenshot and its provenance beside the PR. Crop to the feature being discussed, preserving the relevant label and context. Use an accurate caption such as “two supported cases”, “intermediate review proposal” or “later local illustration”. A crop cannot certify a different commit or stage from its source.

If the audience needs to read text in the screenshot, inspect it at presentation size. Move secondary evidence to a reference page instead of fitting multiple tiny screenshots. Use native diagrams for abstract rules, ownership and interaction paths; do not fabricate screenshots or realistic tool output.

Rendered previews are generated under each deck’s ignored `artifacts/` directory. The root PDFs and editable TeX remain the deliverables. Keep source, status and scope labels with any figure reused outside the deck.

## Factual boundaries

When scope changed in review, explain the accepted result. Validator #20 excludes expanded declaration-consistency work; Astro #198 affects one button; #196's intermediate missing repetition marker is not the final result. Attribute related work to its author.

Separate a source claim, an illustrative example, a recorded test and a current execution. The saved RDFLib example record demonstrates its small graph cases; it is not an application test. A build receipt demonstrates which inputs produced a presentation; it is not evidence that the website or validator is correct today.

## Change and review workflow

1. Edit `source/talk.tex` or `source/reference.tex`; update the speaking prompt with the same claim and scope.
2. If order or PR coverage changes, update `verification/slide-map.json` and the inventory's page references together. Subject IDs remain stable across title edits.
3. Build the affected deck, then run `python3 shared/verify.py`. Normal verification works in a source-only package.
4. Inspect every changed page at full size and the complete deck in overview. Check title fit, diagram meaning, text containment, footer separation and screenshot readability.
5. Refresh current review and clean-rebuild evidence before publication; do not leave an old PDF hash attached to a new review claim.

Automated bounds checks cannot judge whether a sentence is understandable, a card has enough breathing room or a screenshot supports the caption. The final editorial decision still requires reading the rendered slides.
