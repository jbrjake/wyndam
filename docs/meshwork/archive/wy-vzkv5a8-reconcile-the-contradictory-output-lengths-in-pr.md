---
id: wy-vzkv5a8
title: Reconcile the contradictory output lengths in protocol-source-quality.md
status: done
labels: [p2]
verify: contains skills/forging-knowledge-wiki/references/protocol-source-quality.md /assembled length:/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
seq: 130
created: 2026-08-19T18:00Z
---
The file states two different expected output lengths for the assembled per-wiki source-quality file (150–250 lines at `protocol-source-quality.md:67`, and 200–350 stated elsewhere). It generates at 446 in practice.

Pick one canonical range, state it once as an explicit `assembled length:` line, and make the generator honor it.

The verify asserts the single labeled statement exists — a bare grep for either range would already pass today and prove nothing.

## log
- 2026-08-19T18:00Z created
- 2026-09-01T20:03Z open→doing — claimed by claude (a0d4d94b)
- 2026-09-01T20:06Z doing→done — verify exit 0 @ c3dcceb+1
