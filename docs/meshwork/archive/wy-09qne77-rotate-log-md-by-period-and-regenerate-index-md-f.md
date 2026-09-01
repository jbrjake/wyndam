---
id: wy-09qne77
title: Rotate log.md by period and regenerate index.md from frontmatter
status: done
labels: [p1]
verify: contains skills/forging-knowledge-wiki/references/schema-template.md log/YYYY-MM
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 80
created: 2026-08-19T18:00Z
---
The mechanical half of the size-governance fix.

- `log.md` rotates to `log/YYYY-MM.md`; `log.md` becomes an index of periods
- `index.md` is regenerated from page frontmatter, never appended to — if a fact exists only in `index.md`, it is lost
- cross-page links point at pages, never at `#anchors`

The anchors rule is what made the eventual field split require `sed` surgery on 25 stale links, with ~950 lines abandoned as too dangerous to move.

## log
- 2026-08-19T18:00Z created
- 2026-09-01T19:38Z open→done — verify exit 0 @ 9e19907
