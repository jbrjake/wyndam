---
id: wy-s6xsvf5
title: Add a Retracted convention and a required downstream sweep
status: done
labels: [p1]
verify: contains skills/forging-knowledge-wiki/references/schema-template.md /## Retracted/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 90
created: 2026-08-19T18:00Z
---
Nothing in the skill defines what a retraction looks like on disk. `lint.md`'s contradiction check handles source-vs-source disagreement via `## Disputed by`, but has no mechanism for the commoner case where new primary evidence **falsifies** an existing anchored claim. Backlinks check existence symmetry, never validity propagation — the field wiki's own record states it plainly: *"cleaning a raw does NOT propagate to wiki pages."* Errors replicated four levels deep.

- `## Retracted` convention: overturned claims struck through in place, never silently deleted, with a reason and a link to the disconfirming source
- a `retract |` log format parallel to `ingest |`
- **downstream sweep** as a required sub-step of any correction: grep the corrected phrase across the entire `wiki/` tree — not just direct citers, because level-3 pages inherit phrasing without re-citing. Log it even when zero hits are found
- lint: a `sources:` entry resolving to `notes/` is an **Error**; a page substantially edited in a session whose cited artifacts were never opened is a **Warning**

**Ship this labelled as a workaround.** "Strike through in place, then grep for downstream copies" is a human doing by hand what a justification-based truth maintenance system does natively. The portfolio already has the primitive in **leras** (standing anti-join firing on support's zero crossings, transitively via the DRed cone); see `../../../portfolio/DESIGN-retraction-substrate.md` at the portfolio root, outside this repo, for the ladder from here to there. Correct and cheap now; the durable answer is a computation, not a discipline.

Cross-project note: this task ships only the wyndam-local workaround and is not blocked on leras. The leras-backed durable version is not filed anywhere yet.

## log
- 2026-08-19T18:00Z created
- 2026-09-01T19:42Z open→done — verify exit 0 @ dbaf9f8
