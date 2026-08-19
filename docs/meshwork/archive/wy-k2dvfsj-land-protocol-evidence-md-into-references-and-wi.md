---
id: wy-k2dvfsj
title: Land protocol-evidence.md into references/ and wire it in
status: done
labels: [p0]
verify: all(exists skills/forging-knowledge-wiki/references/protocol-evidence.md, contains skills/forging-knowledge-wiki/SKILL.md /13 reference files/)
docs:
  - skills/forging-knowledge-wiki/references/protocol-evidence.md
  - docs/reviews/2026-08-19-field-lessons.md#§-the-evidence-contract-wyndam-should-ship
seq: 15
created: 2026-08-19T18:00Z
---
`docs/drafts/protocol-evidence.md` is a finished draft of the six-precondition evidence contract, marked *"ready to move into `skills/forging-knowledge-wiki/references/`"*. It is not yet wired in.

Coordinated edits its own header names:

- move the draft to `references/protocol-evidence.md`
- `SKILL.md` reference count 12 → 13 (line 40, and the "~12 reference reads" tally at line 191)
- generation step 3 dispatches it
- `mkdir` for `notes/` and `scripts/` in the generation step
- the six preconditions copy verbatim into the generated `<wiki>/CLAUDE.md`

This is a prerequisite for the `raw/` ÷ `notes/` split and the acquisition step, which both reference the contract.

Not a numbered punchlist item — the draft is real, ready, and otherwise unowned, so it is filed as its own task.

## log
- 2026-08-19T18:00Z created
- 2026-08-19T19:33Z open→doing — claimed by Jon Rubin
- 2026-08-19T19:38Z doing→done — verify exit 0 @ f9fe384+10
