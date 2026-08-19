---
id: wy-nzn84wn
title: Add size ceilings as protocol-lint.md check #1, blocking and posture-independent
status: done
labels: [p0]
verify: contains skills/forging-knowledge-wiki/references/protocol-lint.md /Error at 600/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 40
created: 2026-08-19T18:00Z
---
`protocol-lint.md`'s thirteen checks contain no size check of any kind, and every append-only artifact in the field drifted one to two orders of magnitude past spec: `log.md` 1.8 MB against a "single line per operation" spec, `index.md` 164 KB, `frontiers.md` 231 KB, `CLAUDE.md` 49 KB loaded into every session forever.

Add as check #1, running regardless of growth posture:

- pages: target 150 lines, Warning at 400, **Error at 600** — blocks the next cohort, propose a split along existing H2s
- root files: Error above 100 KB
- `index.md` regenerated from page frontmatter, never appended to
- cross-page links point at pages, never at `#anchors`

A file too big to read is a file that won't be read. In S21 the agent's tool histogram was 33 Bash greps into `raw/` against 2 Reads — it bypassed the wiki entirely, and every quality rule the skill ships was silently voided.

## log
- 2026-08-19T18:00Z created
- 2026-08-19T19:47Z open→doing — claimed by Jon Rubin
- 2026-08-19T19:48Z doing→done — verify exit 0 @ 8a853b8+2
