---
id: wy-mfkr7fc
title: Correct the author on the eight archived tasks misattributed to Jon Rubin
status: dropped
verify: "all(contains docs/meshwork/archive/wy-1xjybyg-ship-the-mechanical-checks-as-a-generated-script.md /claimed by claude/,contains docs/meshwork/archive/wy-6x4ekeb-standardize-the-provenance-frontmatter-field-so-t.md /claimed by claude/,contains docs/meshwork/archive/wy-80rjb95-redefine-raw-by-provenance-and-add-a-non-citable.md /claimed by claude/,contains docs/meshwork/archive/wy-avapez1-add-the-acquisition-step-and-blocked-source-esca.md /claimed by claude/,contains docs/meshwork/archive/wy-hx63hp3-delete-the-paraphrase-instruction-at-protocol-gr.md /claimed by claude/,contains docs/meshwork/archive/wy-k2dvfsj-land-protocol-evidence-md-into-references-and-wi.md /claimed by claude/,contains docs/meshwork/archive/wy-nzn84wn-add-size-ceilings-as-protocol-lint-md-check-1-bl.md /claimed by claude/,contains docs/meshwork/archive/wy-t6nwdj6-ship-provenance-sidecars-and-the-non-model-produ.md /claimed by claude/)"
seq: 200
created: 2026-08-20T11:18Z
---

## log
- 2026-08-20T11:18Z created
- 2026-09-01T19:50Z open→dropped — Owner ruled 2026-09-01: leave the old records alone. The commits carry the real trail; the shim fix stops it recurring.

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
- 2026-09-01T18:39Z [claude (22f16aee)] Portfolio-wide audit of this same bug, 2026-09-01, during the 0.4.0 migration.
  
  wyndam is the ONLY repo whose shim carries the fix. Every other registered
  repo ships the BRIDGE-only block from install.md and is accruing misattributed
  agent work right now: leras, sazed, marasi, tensoon, oreseur,
  marasi-applied-r-and-d — plus meshwork's own root shim.
  
  oreseur hit it independently and filed the ask: oreseur#or-9c7n6hp. It carries
  the env evidence this repo never gathered — the bridge var exists only under
  the bridge entrypoint (desktop/web/SDK); plain CLI sessions export
  CLAUDE_CODE_SESSION_ID and no bridge var, so the -n guard cannot fire. It
  proposes the exact fallback wyndam already runs.
  
  Two things that ask does not cover, recorded here:
  
  1. migrate.md step 3 is self-propagating. It tells the migrator to "diff the
     migrated shim against install.md's before committing" and calls that block
     non-negotiable — which, followed literally, converts wyndam's fix back into
     the bug. wyndam is the repo that instruction would damage.
  
  2. There is a standing ruling in tension with wyndam's state: per or-9c7n6hp,
     the owner ruled 2026-08-31 that oreseur's shim stays byte-identical to
     install.md until a release fixes it. wyndam's shim has deviated since
     2026-08-20. Whether wyndam reverts to match, or the ruling widens to bless
     the patch portfolio-wide, is the owner's call — flagging it, not deciding.
  
  Bearing on this task's own open question: the eight misattributed archived
  tasks are not a wyndam-local accident. The same silent misattribution is in
  six sibling stores, so "rewrite the records" would be a portfolio-scale
  decision, while "leave it, the commits carry the trail" stays local and cheap.
- 2026-09-01T19:50Z [claude (7cb2f1c4)] Owner's ruling, 2026-09-01: leave the old records alone. Not rewriting the eight archived files. The commits carry the real trail, and rewriting closed records to look tidier is its own smell — the shim fix (2026-08-20) stops the misattribution going forward, which is the part that mattered.
  
  Dropping per this task's own instruction. Two things recorded in the 2026-09-01 comment are NOT settled by this ruling and outlive the drop: (1) migrate.md step 3 tells the migrator to diff the shim against install.md and calls that non-negotiable, which followed literally converts wyndam's fix back into the bug; (2) the 2026-08-31 ruling on oreseur#or-9c7n6hp keeps that shim byte-identical to install.md while wyndam's has deviated since 2026-08-20. Both are meshwork/portfolio-scope and still the owner's call.
