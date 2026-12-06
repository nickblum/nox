---
name: plants-knowledge
description: Trace or update plant claims in Terraball, or carry reviewed Terraball data into the Thistle Plants UI through its existing release workflow.
---

- Resolve the child paths using the Nox setup instructions. Read each touched repo's applicable instructions.
- For research and data edits, start with Terraball's `docs/research/knowledge-data-contract.md` and `software/knowledge/README.md`. Keep the taxon or cultivar scope, source locator, and uncertainty with the claim. Edit reviewed inputs and run the documented snapshot rebuild and validation when those inputs change.
- Thistle owns the user's individual plants and observations. Use the taxon identifier for links to Terraball knowledge. Follow `vendor/terraball/README.md` for a release refresh. It pairs the reader and the read-only snapshot from the same revision. Verify the Plants view against the selected release when the work touches the UI.
