---
id: wy-1xjybyg
title: Ship the mechanical checks as a generated script plus PreToolUse hook
status: open
labels: [p0]
verify: exists skills/forging-knowledge-wiki/assets/evidence-lint.py
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/drafts/protocol-evidence.md#§-enforcement-what-a-machine-can-actually-check
needs:
  - "wy-80rjb95"
seq: 50
created: 2026-08-19T18:00Z
---
Highest-value item on the punchlist and it has no dependencies beyond the `raw/` ÷ `notes/` split. Tier 1 of the two-tier design: no daemon, no Rust, just grep and `wc -l`, domain-agnostic.

Checks to ship as an actual executable generated into each wiki, invoked by `protocol-lint.md` rather than described by it:

- ungrounded-raw detection — every `raw/*.md` must have a non-`.md` sibling artifact
- quote-grep — every quoted string attributed to `[[raw/X]]` must appear character-exact in `raw/X` (`grep -F`; the single highest-value check in the system)
- `sources:` resolves to `raw/`, never `notes/`
- size ceilings

The ungrounded-raw one-liner alone would have flagged 18 of 20 fabrications on day one, at zero cost, before a single downstream page inherited them. It took a 180-cohort, six-day, ~180-commit remediation to arrive at a check that is one line of shell.

Verify assumes the script template lands at `assets/evidence-lint.py`; adjust the verify if you file it elsewhere.

## log
- 2026-08-19T18:00Z created
