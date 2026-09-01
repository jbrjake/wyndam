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

## comments
- 2026-09-01T19:32Z [claude (7cb2f1c4)] The truth-audit split (887f1df) added three more protocol-referenced directories to this task's set: notes/lint/ (lint's report file), notes/audits/ (batch reports) and notes/verify/ (the .verify.md records evidence-lint.py's check_verifications reads). Unlike query.md's lint-queue.md these are directories a Write creates on the fly, so nothing dangles today — but they belong in generation step 6's mkdir -p alongside the rest when this task lands, and notes/verify is now load-bearing for a script check.
