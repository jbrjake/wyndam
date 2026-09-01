---
id: wy-epwnd25
title: Expose the retraction substrate as a primitive external citation graphs can consume
status: open
labels: [ask]
verify: contains skills/forging-knowledge-wiki/references/protocol-lint.md /leras/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
relates:
  - wy-s6xsvf5
to: leras
seq: 210
created: 2026-08-19T18:55Z
---
**This is an ask addressed to leras from wyndam.** `to: leras` surfaces it in leras's prime/ready until some task records `answers: wyndam#wy-epwnd25`. It stays in wyndam's store — asks are a read-time join, never a write into the addressee's.

Filed 2026-08-19 without the key: v0.3.2, pinned then, refused `to:`, and the `leras` label was the workaround nobody there would see. Pin moved to v0.4.0 on 2026-09-01 and the key was added, as this body prescribed.

Wyndam wikis need transitive retraction: withdraw support for a claim, and every claim whose justification is now empty retracts automatically, while claims with surviving alternative support stay. That is a justification-based truth maintenance system, and leras already has the primitive — a standing anti-join firing and un-firing on support's zero crossings, transitively via the DRed cone.

The ladder from the current hand-rolled workaround to the real thing is written up at `../../../portfolio/DESIGN-retraction-substrate.md` (portfolio root, outside this repo).

What wyndam would need from leras: the retraction behavior reachable by an external consumer whose "facts" are a markdown citation graph — pages citing artifacts, artifacts supporting claims — rather than leras's own internal relations.

**Not urgent and not blocking.** `wy-s6xsvf5` ships the workaround now — strike through in place, then grep the tree for downstream copies — and the review explicitly labels that a workaround: a human doing by hand, unreliably, what the engine does natively. Errors propagated four levels deep in the field wiki precisely because nothing did this automatically.

The `verify:` here guards the wyndam-side wiring — `protocol-lint.md` naming leras as the retraction mechanism — since a verify running in this repo cannot observe leras. Expect the ask to be answered from leras before this verify can pass.

## log
- 2026-08-19T18:55Z created

## comments
- 2026-09-01T23:09Z [claude (a0d4d94b)] G0 of the ladder landed 2026-09-01 (leras#le-f14a5xd, closed): the relational schema holds against the deployed wiki's 1,305 real citations, with one amendment — justifications get members, so joint support and claim antecedents both express — and five sized residues. Write-up: ../../../portfolio/DESIGN-retraction-substrate-G0-schema.md.
  
  Two consequences for this ask. First, what wyndam would need from leras is now stated in relations rather than in prose, so the ask can be answered concretely when the owner arms G3+. Second, the spike found that the corpus does not record the edge the cascade most needs — a claim resting on another claim — which is wyndam's problem, not leras's: closed at the source by wy-dnfa8q5 (the 'via [[Page]]' convention, shipped 2026-09-01). This ask stays open and unblocking; G2 (leras#le-ys5mv15) is armed behind G1 in tensoon.
