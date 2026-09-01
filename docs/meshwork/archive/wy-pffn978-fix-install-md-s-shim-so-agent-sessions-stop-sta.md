---
id: wy-pffn978
title: Fix install.md's shim so agent sessions stop stamping as the repo owner
status: dropped
labels: [ask]
discovered-from: wy-mfkr7fc
to: meshwork
seq: 15
created: 2026-09-01T18:38Z
verify: contains docs/meshwork/wy-pffn978-fix-install-md-s-shim-so-agent-sessions-stop-sta.md /2026-[0-9-]+ meshwork fixed install.md/
---

**Ask to meshwork, found during wyndam's 0.4.0 migration.** `install.md`'s
canonical shim gates the author block on `$CLAUDE_CODE_BRIDGE_SESSION_ID`
alone. That variable is set in no Claude Code session — the real one is
`$CLAUDE_CODE_SESSION_ID` — so the guard never fires, `MESHWORK_AUTHOR` is
never exported, and every agent claim, comment and close silently records the
repo owner's `default_author`.

Evidence, this session, through wyndam's patched shim:
`comment added as [claude (22f16aee)]` — the session tag. The stock shim
yields `Jon Rubin` on the same call.

Blast radius, audited 2026-09-01: **every registered repo except wyndam** ships
the BRIDGE-only shim — leras, sazed, marasi, tensoon, oreseur,
marasi-applied-r-and-d, and meshwork's own root shim. Their stores are
accruing misattributed agent work right now. wyndam paid this already:
`wy-mfkr7fc` exists because eight archived P0 tasks credit the human for a
model's edits.

`migrate.md` step 3 makes it self-propagating — it tells the migrator to
"diff the migrated shim against install.md's before committing", which
converts wyndam's fix back into the bug.

The patch wyndam runs, offered verbatim:

```sh
_sid="${CLAUDE_CODE_BRIDGE_SESSION_ID:-$CLAUDE_CODE_SESSION_ID}"
if [ -z "$MESHWORK_AUTHOR" ] && [ -n "$_sid" ]; then
  export MESHWORK_AUTHOR="claude (${_sid%%-*})"
fi
```

Keeping BRIDGE first preserves bridge sessions; `%%-*` truncates the UUID to
its first segment so the author stays short. Asked of meshwork: fix
`install.md`'s shim, fix step 3's diff instruction, and decide whether the
already-deployed shims get swept.

A verify here cannot observe the meshwork repo, so this closes on an
owner-written dated marker in this file.

## log
- 2026-09-01T18:38Z created
- 2026-09-01T18:39Z open→dropped — Duplicate of oreseur#or-9c7n6hp, filed 2026-09-01T03:23Z — same ask to meshwork, same patch, better env evidence. Missed at filing because prior-art search hit wyndam, leras and meshwork's own store; asks live in the SENDER's store, so the addressee's store can never show them. The portfolio-wide audit this carried is preserved on wy-mfkr7fc.
