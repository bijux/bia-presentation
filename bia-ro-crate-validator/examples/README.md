# Small reference examples

These local JSON-LD documents explain the author diagrams. They are teaching examples, not full BIA submissions or evidence of a production failure.

- `explicit-reference.json` uses an `@id` object for Alice without string coercion. The smaller `explicit-reference-fragment.json` is the slide excerpt, not a standalone document.
- `reference-context.json` uses a custom context with `@type: @id`, making the author string a node reference.
- `literal-context.json` omits that coercion, making the same author string literal text.
- The two `*-expected-expansion.json` files show the expected expanded meanings.

The [JSON-LD type-coercion specification](https://www.w3.org/TR/json-ld11/#type-coercion) explains this distinction. [RO-Crate structure](https://www.researchobject.org/ro-crate/specification/1.1/structure.html) provides the separate context for ordinary crate references. Do not present the custom string example as the normal BIA encoding.

The [retained check](../verification/context-examples.json) records the actual check using RDFLib 7.6.0: each custom-context graph matched its expected expansion graph; author was a URIRef or Literal respectively; the explicit-reference object remained a URIRef without coercion. Input hashes bind that saved result. This compares RDF meaning, not JSON key order or every processor’s exact output bytes. No remote context was loaded and no application tests were rerun for this illustration.
