---
id: wy-0h815k8
title: Persist background-agent research reports to raw/ before synthesis
status: done
labels: [p2]
verify: contains skills/forging-knowledge-wiki/references/protocol-grow.md /negative-search/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
seq: 160
created: 2026-08-19T18:00Z
---
Write background-agent research reports verbatim into `raw/` before synthesizing from them — **including their negative-search sections**.

The most expensive-to-regenerate knowledge is what was already checked and came up empty; today it evaporates with the session context. This also interacts with Precondition 6 (Consultation), which requires a declared search naming what was *not* searched.

## log
- 2026-08-19T18:00Z created
- 2026-09-01T22:53Z open→doing — claimed by claude (a0d4d94b)
- 2026-09-01T22:55Z doing→done — verify exit 0 @ eb99089+1

## comments
- 2026-09-01T22:55Z [claude (a0d4d94b)] Filed the reports under notes/research/ rather than raw/, deliberately. The punchlist line said raw/, but the same review's P0 item 2 redefined raw/ by provenance — a background agent's report is model-authored prose, so filing it in raw/ would reintroduce the curated-note-as-evidence defect. Verbatim persistence (the punchlist's actual concern) is preserved; citability is not. protocol-grow.md states the report is a map, never a source.
