---
id: wy-epwnd25
title: Expose the retraction substrate as a primitive external citation graphs can consume
status: open
labels: [ask, leras]
verify: contains skills/forging-knowledge-wiki/references/protocol-lint.md /leras/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
relates:
  - wy-s6xsvf5
seq: 210
created: 2026-08-19T18:55Z
---
**This is an ask addressed to leras from wyndam — but it does not yet surface there.** meshwork v0.3.2, the version this repo pins, has no ask support: `to:` is refused by `add --batch` as an unknown frontmatter key and there is no `to` column in the task schema. The skill text documents the feature ahead of the binary. So this is filed as an ordinary wyndam task carrying the `leras` label, and **nobody working in leras will see it**.

To actually reach leras, either bump `.meshwork-version` once a release implements asks and add `to: leras`, or file a companion task directly in leras's own store (alias `le`).

Wyndam wikis need transitive retraction: withdraw support for a claim, and every claim whose justification is now empty retracts automatically, while claims with surviving alternative support stay. That is a justification-based truth maintenance system, and leras already has the primitive — a standing anti-join firing and un-firing on support's zero crossings, transitively via the DRed cone.

The ladder from the current hand-rolled workaround to the real thing is written up at `../../../portfolio/DESIGN-retraction-substrate.md` (portfolio root, outside this repo).

What wyndam would need from leras: the retraction behavior reachable by an external consumer whose "facts" are a markdown citation graph — pages citing artifacts, artifacts supporting claims — rather than leras's own internal relations.

**Not urgent and not blocking.** `wy-s6xsvf5` ships the workaround now — strike through in place, then grep the tree for downstream copies — and the review explicitly labels that a workaround: a human doing by hand, unreliably, what the engine does natively. Errors propagated four levels deep in the field wiki precisely because nothing did this automatically.

The `verify:` here guards the wyndam-side wiring — `protocol-lint.md` naming leras as the retraction mechanism — since a verify running in this repo cannot observe leras. Expect the ask to be answered from leras before this verify can pass.

## log
- 2026-08-19T18:55Z created
