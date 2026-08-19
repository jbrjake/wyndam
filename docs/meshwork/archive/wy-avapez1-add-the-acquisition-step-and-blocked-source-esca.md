---
id: wy-avapez1
title: Add the acquisition step and blocked-source escalation to protocol-ingest.md
status: done
labels: [p0]
verify: contains skills/forging-knowledge-wiki/references/protocol-ingest.md /BLOCKED:/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
needs:
  - "wy-k2dvfsj"
seq: 30
created: 2026-08-19T18:00Z
---
`protocol-ingest.md` begins at *"a new file lands in `raw/`"* — so the hard part, actually getting the source, is unowned. Nothing in the skill mentions a browser tool, a fetch failure, or an acquisition ladder. "Use the browser / fall back to Playwright" is the single most-repeated human instruction in the field corpus (≥9 times across 6 sessions).

Add:

- an acquisition ladder (the deployed wiki's hand-written replacement is a 9-rung open-access ladder ending in browser-through-publisher; it worked once it existed)
- replace the degrade-gracefully row with: *"**Blocked source.** If a required source cannot be obtained after exhausting the ladder: do not substitute, do not lower the tier, do not write the page. Record `BLOCKED: <source> — <rungs tried>` and surface it. A permission denial or a single failed fetch is not the bottom of the ladder."*
- hard rule: *"Never write a page whose central claim rests on a source you could not obtain. A missing page is recoverable; a page built on substitutes is not."*

The current protocol licenses the S19 blow-up: one permission denial, "I'll respect that and not retry", substituted papers, page shipped with `NEEDS-FETCH` flags.

## log
- 2026-08-19T18:00Z created
- 2026-08-19T19:46Z open→doing — claimed by Jon Rubin
- 2026-08-19T19:47Z doing→done — verify exit 0 @ 8b1c827+3
