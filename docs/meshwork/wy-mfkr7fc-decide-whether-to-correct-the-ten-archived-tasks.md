---
id: wy-mfkr7fc
title: Correct the author on the eight archived tasks misattributed to Jon Rubin
status: open
verify: "all(contains docs/meshwork/archive/wy-1xjybyg-ship-the-mechanical-checks-as-a-generated-script.md /claimed by claude/,contains docs/meshwork/archive/wy-6x4ekeb-standardize-the-provenance-frontmatter-field-so-t.md /claimed by claude/,contains docs/meshwork/archive/wy-80rjb95-redefine-raw-by-provenance-and-add-a-non-citable.md /claimed by claude/,contains docs/meshwork/archive/wy-avapez1-add-the-acquisition-step-and-blocked-source-esca.md /claimed by claude/,contains docs/meshwork/archive/wy-hx63hp3-delete-the-paraphrase-instruction-at-protocol-gr.md /claimed by claude/,contains docs/meshwork/archive/wy-k2dvfsj-land-protocol-evidence-md-into-references-and-wi.md /claimed by claude/,contains docs/meshwork/archive/wy-nzn84wn-add-size-ceilings-as-protocol-lint-md-check-1-bl.md /claimed by claude/,contains docs/meshwork/archive/wy-t6nwdj6-ship-provenance-sidecars-and-the-non-model-produ.md /claimed by claude/)"
seq: 200
created: 2026-08-20T11:18Z
---

## log
- 2026-08-20T11:18Z created

## comments
- 2026-08-20T11:21Z [claude (2776bb40)] Discovered while closing wy-ybc3qmp. docs/meshwork/meshwork (the shim)
  tagged agent sessions off $CLAUDE_CODE_BRIDGE_SESSION_ID, which is not set
  in any Claude Code session — the real variable is $CLAUDE_CODE_SESSION_ID.
  So the guard never fired, every agent run fell through to config's
  default_author = "Jon Rubin", and eight archived P0 tasks now record Jon
  as having claimed and closed work an agent did.
  
  The shim is fixed going forward (commit below) and now yields
  "claude (<short-session-id>)". wy-ybc3qmp's own two entries were corrected
  by hand.
  
  What is left is a judgment call, not a mechanical one: whether to rewrite
  the eight archived files. Arguments for — the store is the audit trail for
  a project whose entire subject is not letting a model's output pass as
  something it isn't, and an authorship line that credits the human for the
  model's edits is exactly that failure in miniature. Arguments against — it
  is history, the commits themselves carry the real trail, and rewriting
  closed records to look tidier has its own smell.
  
  Jon's call. Drop this task if the answer is "leave it".
