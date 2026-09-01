---
id: wy-0mgd78a
title: Make structural checks posture-independent and stop accretion-only cohorts
labels: [p1]
verify: contains skills/forging-knowledge-wiki/references/domain-tuning-interview.md /does not remove the structural checks/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-cross-cutting-prose-decays-mechanism-holds
needs:
  - "wy-nzn84wn"
seq: 105
status: done
created: 2026-08-19T19:10Z
---
The `autonomous` growth posture is a trap as currently specified. Its stated bargain is "proceed without confirmation; lint catches issues retroactively" — and lint does not.

Evidence from the four lowest-supervision sessions (2 human turns each, 128–213 tool calls): the output shape is identical every time — raw files in, edits appended to one already-oversized page, and **zero new wiki pages, zero splits**. That is a wiki accreting instead of building. Every structural repair in the entire corpus was owner-initiated.

Three changes:
- a fixed subset of checks runs **regardless of posture**: size ceilings, raw-provenance, orphans, dangling links. Reword the interview: *"Autonomous removes the confirmation prompts. It does not remove the structural checks — those always run."*
- add a grow stop condition: *"If the cohort plan contains no new page — only edits to existing pages — stop and ask whether a split is the actual work."*
- add a growth-ratio line to the lint report: if `raw/` grew and `wiki/` page count did not, say so at Error severity.

Also fix the related decay: a terse continuation instruction ("keep processing…") must not silently upgrade a configured `batch-of-N` posture to autonomous. The posture value in `CLAUDE.md` is binding regardless of how the continuation is phrased.

## log
- 2026-08-19T19:10Z created
- 2026-09-01T19:47Z open→done — verify exit 0 @ 964105f
