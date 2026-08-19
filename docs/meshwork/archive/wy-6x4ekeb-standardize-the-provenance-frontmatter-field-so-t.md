---
id: wy-6x4ekeb
title: Standardize the provenance frontmatter field so the checks are writable
labels: [p0]
verify: contains skills/forging-knowledge-wiki/references/protocol-page-types.md /provenance/
docs:
  - skills/forging-knowledge-wiki/references/protocol-evidence.md#§-what-is-enforced-and-what-is-not
  - docs/reviews/2026-08-19-field-lessons.md#§-the-evidence-contract-wyndam-should-ship
needs:
  - "wy-80rjb95"
seq: 22
status: done
created: 2026-08-19T19:10Z
---
Add ONE mandatory, machine-parsable provenance field to the universal frontmatter in `protocol-page-types.md`, with quoted paths, and document it in `obsidian-conventions.md` (`[[raw/…]]` = artifact only, `[[notes/…]]` = commentary).

This is a blocking precondition for the mechanical checks, not hygiene. The deployed wiki did the provenance *work* and recorded it in a form no script can read: six competing field names (`pdf-on-disk` 61 files, `fetch-method` 66, `fidelity` 68, `provenance` 52, `provenance-notes` 34, `sources` 30, plus one-off `on-disk-primaries`), prose-valued rather than path-valued, paths unquoted despite containing spaces. One file says `pdf-on-disk: NO` and is still cited.

Consequence: 59 of 173 cited notes declare no artifact at all and 18 declare something unparseable. Ban prose provenance outright — not because prose is dishonest, but because prose is unauditable at 1,363 citations.

## log
- 2026-08-19T19:10Z created
- 2026-08-19T19:40Z open→doing — claimed by Jon Rubin
- 2026-08-19T19:40Z doing→done — verify exit 0 @ a215e79+3
