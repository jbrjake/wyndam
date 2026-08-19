---
id: wy-1xjybyg
title: Ship the mechanical checks as a generated script plus PreToolUse hook
status: done
labels: [p0]
verify: exists skills/forging-knowledge-wiki/assets/evidence-lint.py
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - skills/forging-knowledge-wiki/references/protocol-evidence.md#§-what-is-enforced-and-what-is-not
needs: [wy-80rjb95, wy-nzn84wn, wy-t6nwdj6]
seq: 50
created: 2026-08-19T18:00Z
---
Highest-value item on the punchlist. Tier 1 of the two-tier design: no daemon, no Rust, just grep, `sha256`, and `wc -l` — domain-agnostic.

Depends on three things that must land first, because each one is what makes a check *writable*: the `raw/` ÷ `notes/` split (paths become classifiable), the standardized provenance field (frontmatter becomes parsable), and the custody sidecars (there is something to hash-check).

Checks to ship as an actual executable generated into each wiki, invoked by `protocol-lint.md` rather than described by it:

- ungrounded-raw detection — every `raw/*.md` must have a non-`.md` sibling artifact
- quote-grep — every quoted string attributed to `[[raw/X]]` must appear character-exact in `raw/X` (`grep -F`; the single highest-value check in the system)
- `sources:` resolves to `raw/`, never `notes/`; no citation chain terminates in a note
- no `[[raw/…]]` link resolves by **basename guess** — full path or fail (the fallback that hid nine broken links in June)
- sidecar integrity — every cited artifact has a `.prov.yml`, `bytes` + `sha256` match now, derived artifacts reproduce byte-exactly
- locus resolution — page ≤ page count, line ≤ line count
- no `NEEDS-FETCH` marker on a load-bearing claim in a shipped page (289 such markers across 44 pages in the deployed wiki — pages written first, sources requested afterward)
- size ceilings

The ungrounded-raw one-liner alone would have flagged 18 of 20 fabrications on day one, at zero cost, before a single downstream page inherited them. It took a 180-cohort, six-day, ~180-commit remediation to arrive at a check that is one line of shell.

Verify assumes the script template lands at `assets/evidence-lint.py`; adjust the verify if you file it elsewhere.

## log
- 2026-08-19T18:00Z created
- 2026-08-19T19:49Z open→doing — claimed by Jon Rubin
- 2026-08-19T20:01Z doing→done — verify exit 0 @ eced368+4
