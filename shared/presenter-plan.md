# Presenter plan

These timings are suggestions for rehearsal, not measured delivery times. Each talk has 12 main slides; allow roughly 12–15 minutes and then questions. The supporting pages answer specific questions and do not need to be presented in sequence.

## Validator talk

**Opening sentence:** “These changes help a study's fields and links keep their meaning as the metadata moves through our tools.”

| Pages | Suggested time | What to explain | What the audience should take away |
| --- | --- | --- | --- |
| 1–3 | 2–3 minutes | Start with the study, contributor, protocol and image. Separate checks on incoming submissions from checks on shared definitions during development. | The system has two different responsibilities. |
| 4–6 | 3 minutes | Use one field name, a leap-day example and the optional abstract. Say what changes for Python and what remains a JSON date string. | Small model changes have precise effects. |
| 7–8 | 3 minutes | Point to Alice's explicit reference, then the custom string example and the context setting. | The same characters can mean text or a link; preserving the setting preserves that distinction. |
| 9–11 | 3 minutes | Read the three questions, follow the same item through the two rules, and distinguish problem from incomplete. | Rules need checking, and an unfinished check cannot count as a pass. |
| 12 | 1 minute | Give the merged/open boundary and credit related work. | Three original contributions are merged; #20 is still awaiting approval in the retained record. |

### Two useful audience checks

After page 8, ask: **“If the setting that marks this string as a link disappears, what does the value become?”** Give listeners time to answer “text.” This checks the idea, not their memory of JSON-LD terminology.

After page 11, ask: **“If the checker stops before producing its report, can we treat that as a pass?”** The answer should be no. Then name the two distinct failure cases: it found a problem, or it did not complete.

### Terms to explain when they first matter

| Term | Say this first | Detail for a question |
| --- | --- | --- |
| RO-Crate | Metadata that describes research data and related people, methods and links. | Data may be local or external; the example is a fragment, not a minimum complete submission. |
| Vocabulary | The shared dictionary of field names and relationships. | The source vocabulary also includes formal declarations and rules. |
| Context | Instructions for reading a field's name and value. | JSON-LD maps terms to identifiers and can specify whether a string is a reference. |
| Named-group satisfiability | Whether a defined group could contain any item. | An impossible group need not make the whole rule set inconsistent if it stays empty. |
| Profile check | Whether the rules use a supported form. | The development checker checks the OWL 2 DL profile within its stated scope. |

### Questions and backup pages

- **“Did this change the scientific meaning of voxel size?”** Page 14: the PR adds missing Python declarations and tests the reading path; it does not infer units.
- **“Do callers have to change?”** Page 16: Python date values differ from JSON-mode strings; callers expecting strings need to adapt.
- **“Does this make all submissions scientifically valid?”** Page 18: explain the checker scope and the separate submission path.
- **“Why is #20 still open?”** Page 21: show the retained status and context-only scope. Do not infer a new approval.
- **“What context forms are supported?”** Pages 19–20: use the technical scope instead of promising universal serializer support.

## Astro talk

**Opening sentence:** “I will show these changes through three things a visitor needs to do: reach files, read metadata and use the controls.”

| Pages | Suggested time | What to explain | What the audience should take away |
| --- | --- | --- | --- |
| 1–2 | 1 minute | Establish the three visitor tasks. | This is a small set of related improvements, not a PR-number recital. |
| 3–4 | 2–3 minutes | Explain the two supported file destinations and the grouped dataset view. | The right action depends on the page's available views. |
| 5–6 | 2 minutes | Show independent metadata fields, readable dimensions and term links. | Present what exists clearly without changing the source value. |
| 7–9 | 3 minutes | Follow one selected filter, one Tab path and one labelled contact row. | The interface keeps choices and destinations understandable. |
| 10–11 | 2–3 minutes | Explain each browser repair's cause and the document boundary diagram. | The supporting fixes have specific causes and limited scope. |
| 12 | 1 minute | Return to the visitor tasks and invite questions. | The appendix contains the complete contribution record. |

### Two useful audience checks

After page 3, ask: **“Are these two images before and after, or two supported situations?”** They are two situations. Point to the available embedded views as the condition.

After page 8, ask: **“How many times does Tab stop on this model action in the recorded improved case?”** One. Keep the wording tied to the recorded comparison rather than all browsers or assistive technology.

### Questions and backup pages

- **“Where are the other PRs?”** Page 14 and the README account for all 23 merged contributions.
- **“Did grouping remove the repeated text?”** Page 16 separates the intermediate proposal from the final reviewed patch, which restored it.
- **“Did this change the data values or backend search?”** Pages 17–18 distinguish display formatting and selection handling from source data or backend changes.
- **“Did all buttons change?”** Page 19 limits #198 to its one mailing-list button.
- **“Was the entire site proven equivalent?”** Page 21 limits the retained comparisons to their recorded scope.

## Delivery habits

Use full-screen PDF presentation mode. Say the point of the slide, point to the example, then explain the change. Give a listener a moment to read a code fragment or screenshot before speaking over it.

Treat the notes as prompts rather than a script to read aloud. Keep source identifiers available in footers and notes; use a PR number in speech when it helps someone locate the work. Avoid reading every source qualifier aloud when the slide already states it, but preserve a qualification whenever leaving it out would change the claim.

For the same meeting, present the website talk first if the team needs a familiar entry point. Present the validator first if its open review is the meeting's decision. This is a delivery choice; each deck remains independent.
