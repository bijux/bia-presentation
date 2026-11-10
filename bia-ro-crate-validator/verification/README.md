# Verification evidence

`build-receipt.json` records actual local rendering inputs and the PDF hash of a successful build. `checks.json` validates that pair, font embedding, page bounds, stable PDF destinations, source links, the slide map and PR coverage. Normal verification works without Git or ignored logs; `--history` additionally checks original first-addition commits.

`slide-map.json` maps each physical page to a stable subject identifier. Source inventories and historical screenshot checks remain separate from the receipt. Unused retained assets do not become rendering dependencies merely because they exist.

`review.md` describes rendered editorial review. `rebuild.json` records the clean source-export check. Tests and previews are ignored under `../artifacts/`. Automated text bounds do not prove card containment, footer clearance, image readability or semantic correctness. No application tests or live-site checks are implied.
