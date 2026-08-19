---
id: wy-hx63hp3
title: Delete the paraphrase instruction at protocol-grow.md:92
status: done
labels: [p0]
verify: contains skills/forging-knowledge-wiki/references/protocol-grow.md /quote load-bearing claims verbatim/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-central-defect-the-evidence-layer-was-forged
seq: 10
created: 2026-08-19T18:00Z
handoff: |
  Store adopted this session; nothing in the punchlist is started yet.
  Begin here: skills/forging-knowledge-wiki/references/protocol-grow.md
  line 92 carries 'Use canonical vocabulary from CLAUDE.md; rewrite source
  language into the wiki's voice rather than quoting verbatim.' That
  single line instructs the failure mode the whole review is about —
  delete it and replace with the verbatim-quoting rule. The verify greps
  protocol-grow.md for 'quote load-bearing claims verbatim', which returns
  zero hits today, so it is armed and will stay red until the replacement
  text lands. Note the ordering the graph already encodes: wy-k2dvfsj
  (land docs/drafts/protocol-evidence.md into references/) gates both wy-80rjb95
  (raw/ vs notes/ split) and wy-avapez1 (acquisition step), and the split
  in turn gates wy-1xjybyg (the evidence-lint script). The script is the
  highest-value item on the list per the review, so clearing wy-k2dvfsj
  early unblocks the most. Verifies across all 17 were red-checked at
  filing time: every target string had zero hits and every target path was
  absent.
---
`references/protocol-grow.md` line 92 currently ships: *"Use canonical vocabulary from `CLAUDE.md`; rewrite source language into the wiki's voice rather than quoting verbatim."*

This line actively instructs the behavior that caused the field catastrophe. The deployed wiki's emergency patch (rule 4, *"NEVER gloss… paraphrase forbidden"*) directly contradicts it, and the deployed `protocols/grow.md` still carries the original unpatched.

Replace with: quote load-bearing claims verbatim with attribution; paraphrase only as labeled commentary, never as source content.

One-line fix, highest damage-to-effort ratio on the punchlist.

## log
- 2026-08-19T18:00Z created
- 2026-08-19T19:29Z open→doing — claimed by Jon Rubin
- 2026-08-19T19:30Z doing→done — verify exit 0 @ af204b6+2
