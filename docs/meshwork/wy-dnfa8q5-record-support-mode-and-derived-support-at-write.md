---
id: wy-dnfa8q5
title: Record support mode and derived support at write time
status: open
labels: [p1]
discovered-from: wy-epwnd25
verify: contains skills/forging-knowledge-wiki/references/obsidian-conventions.md /derived support/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 115
created: 2026-09-01T23:04Z
---

Two facts a retraction needs are not written down anywhere in a wyndam wiki, and neither can be reconstructed later. Both were sized by the G0 schema spike against the deployed wiki (portfolio/DESIGN-retraction-substrate-G0-schema.md, leras#le-f14a5xd, closed 2026-09-01).

**1. Support mode — joint or alternative.** 95 lines in the deployed wiki cite 2–6 artifacts at once, and nothing says whether all of them are load-bearing or any one would do. Prose heuristics read 50 as conjunctive, 23 as disjunctive, 22 with no connective at all — which is a guess, not data. The default is not neutral: read as alternative, a claim whose support was joint survives the withdrawal of half of it, silently. That is a false survival in exactly the place a retraction substrate is supposed to earn its keep.

**2. Derived support — a claim resting on another claim.** Up to 677 page-to-page links across 68 of 70 pages sit in assertions with no artifact on the line. A `[[wikilink]]` in prose is navigation or inheritance and markdown cannot tell them apart. This is the edge the field's fabricated source propagated four levels down, and it is the one edge the corpus never recorded — the review's own remediation note ("cleaning a raw does NOT propagate to wiki pages") is that gap, stated from the other side.

Neither is a schema problem: G0 showed the relational shape carries both (a claim is a disjunction of justifications; a justification is a conjunction of antecedents, artifacts or claims). They are a **write-time** problem — the corpus has to start saying it, and the marginal cost at write time is a few characters, against an unrecoverable loss afterwards.

## Shape

- A citation syntax for joint support, so `A and B together support this` is distinguishable from `either would do`. Lands in `references/obsidian-conventions.md` beside the existing `[[raw/…]]` rules, and in the evidence contract, since Precondition 3 already governs how a claim names its support.
- A way to cite a page **as support**, distinct from a navigational link — so an inherited claim records what it inherited from. `see-also` already carries navigation; derived support needs its own mark.
- Then the mechanical half: `evidence-lint.py` can see an assertion line whose only link is a page link, which is the 677-edge class. Whether that is a warning or a note depends on how noisy it proves on a real wiki — measure before choosing.

## Why now rather than after G1

G1 extracts a claim graph from the corpus and G2 cascades it. Neither can invent these edges: extraction reads what is written. Every page written before the convention lands is a page whose support mode and derived support are gone for good, and the wiki grows every session.

## log
- 2026-09-01T23:04Z created
