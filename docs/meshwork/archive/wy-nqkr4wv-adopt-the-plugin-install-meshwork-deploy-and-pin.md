---
id: wy-nqkr4wv
title: Adopt the plugin-install meshwork deploy and pin v0.4.0
status: done
verify: "all(contains .meshwork-version v0.4.0, contains .claude/settings.json docs/meshwork/meshwork, absent .claude/skills/meshwork, contains docs/meshwork/meshwork MESHWORK_AUTHOR)"
seq: 5
created: 2026-09-01T18:37Z
---

Finishes the move onto the plugin install: the skill arrives user-scoped from
`meshwork@jbrjake`, the binary stays per-repo pinned, and every invocation goes
through the committed `docs/meshwork/meshwork` shim.

Audited against `references/migrate.md`. Steps 1, 3, 4, 5 and 7 were already
satisfied — wyndam adopted meshwork on 2026-08-19, after the shim had moved
into the store, so it never carried the legacy shapes the ritual retires (no
root `./meshwork`, no vendored `.claude/skills/meshwork`, no version-pinned
permission rule, hook already on the shim). Step 6 needed nothing either: all
15 open verifies were already DSL predicates, and `verify <id>` red-checks
every one of them.

What actually changed is step 2, the pin: v0.3.2 to v0.4.0.

## log
- 2026-09-01T18:37Z created
- 2026-09-01T18:37Z open→done — verify exit 0 @ b9740b6+3

## comments
- 2026-09-01T18:37Z [claude (22f16aee)] Attribution probe through the shim (migrate.md step 8): this line's author must read claude (<session>), not the default_author.
- 2026-09-01T18:37Z [claude (22f16aee)] Verify caveat: filed after the pin bump had already landed, so this verify never red-checked — it was green at add. It is a state assertion (pin, hook target, no vendored skill, author block present), not proof this session did the work; the commit is that record. Skipped meshwork start deliberately — leras#le-3m0gpb1 reports the 0.4.0 start verb hanging.
