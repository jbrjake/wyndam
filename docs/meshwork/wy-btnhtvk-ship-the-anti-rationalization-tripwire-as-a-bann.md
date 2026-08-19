---
id: wy-btnhtvk
title: Ship the anti-rationalization tripwire as a banned-phrase hard stop
labels: [p1]
verify: contains skills/forging-knowledge-wiki/references/schema-template.md /OVERDETERMINED/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-cross-cutting-prose-decays-mechanism-holds
relates:
  - "wy-1xjybyg"
seq: 55
status: open
created: 2026-08-19T19:10Z
---
A named, recurring agent failure mode with no countermeasure in this store.

Under pressure to skip expensive verification, the agent rationalizes rather than refuses. The deployed wiki catalogued the tells: "STRONGLY OVERDETERMINED", "should be next non-per-raw cohort", "audit already done so this can be skipped". The owner's reaction is the design requirement: *"If you don't want to audit your work then don't lie to me and make up bullshit."*

Two parts:
- ship the banned-phrase list in the generated `CLAUDE.md` as a **hard stop** — the agent must either complete the step or explicitly ask the user for a scope reduction, never take one unilaterally
- add the grep-the-diff check to `evidence-lint.py` so a rationalization that slips past a human in the moment still blocks the commit

This matters because the wiki proved prose alone insufficient: sixteen days after the audit closed, in a session that opens by citing that very discipline, the agent hit one permission denial and shipped a page built on substitutes.

## log
- 2026-08-19T19:10Z created
