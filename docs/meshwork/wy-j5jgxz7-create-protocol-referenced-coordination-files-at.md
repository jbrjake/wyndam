---
id: wy-j5jgxz7
title: Create protocol-referenced coordination files at bootstrap
status: open
labels: [p2]
verify: contains skills/forging-knowledge-wiki/SKILL.md /lint-queue/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
seq: 140
created: 2026-08-19T18:00Z
---
`protocol-query.md:46` promises to append to `lint-queue.md` ("create if missing"). Across 3,154 field files it was never created, and nothing ever noticed its absence.

Sweep the protocols for every file they reference, and create them at generation time so the promise is structural rather than conditional.

## log
- 2026-08-19T18:00Z created
