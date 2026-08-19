---
id: wy-hx63hp3
title: Delete the paraphrase instruction at protocol-grow.md:92
status: open
labels: [p0]
verify: contains skills/forging-knowledge-wiki/references/protocol-grow.md /quote load-bearing claims verbatim/
docs:
  - REVIEW-field-lessons-2026-08-19.md#§-punchlist
  - REVIEW-field-lessons-2026-08-19.md#§-the-central-defect-the-evidence-layer-was-forged
seq: 10
created: 2026-08-19T18:00Z
---
`references/protocol-grow.md` line 92 currently ships: *"Use canonical vocabulary from `CLAUDE.md`; rewrite source language into the wiki's voice rather than quoting verbatim."*

This line actively instructs the behavior that caused the field catastrophe. The deployed wiki's emergency patch (rule 4, *"NEVER gloss… paraphrase forbidden"*) directly contradicts it, and the deployed `protocols/grow.md` still carries the original unpatched.

Replace with: quote load-bearing claims verbatim with attribution; paraphrase only as labeled commentary, never as source content.

One-line fix, highest damage-to-effort ratio on the punchlist.

## log
- 2026-08-19T18:00Z created
