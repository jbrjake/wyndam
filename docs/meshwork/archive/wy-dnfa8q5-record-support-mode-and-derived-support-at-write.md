---
id: wy-dnfa8q5
title: Record support mode and derived support at write time
status: done
labels: [p1]
discovered-from: wy-epwnd25
verify: contains skills/forging-knowledge-wiki/references/obsidian-conventions.md /derived support/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 115
created: 2026-09-01T23:04Z
---

Two facts a retraction needs are never written down in a wyndam wiki, and neither can be reconstructed afterwards. Both were sized by the G0 schema spike against the deployed wiki; the numbers and the schema argument are in `../../../portfolio/DESIGN-retraction-substrate-G0-schema.md` (leras#le-f14a5xd, closed 2026-09-01).

**Support mode — joint or alternative.** 95 lines in the deployed wiki cite 2–6 artifacts at once and nothing says whether all are load-bearing or any one would do. The default is not neutral: read as alternative, a claim whose support was joint survives the withdrawal of half of it, silently.

**Derived support — a claim resting on another claim.** Up to 677 page-to-page links across 68 of 70 pages sit in assertions with no artifact on the line, and markdown cannot tell navigation from inheritance. This is the edge the fabricated source propagated four levels down; the review's "cleaning a raw does NOT propagate to wiki pages" is the same gap stated from the other side.

Neither is a schema problem — G0 showed the relations carry both. They are a **write-time** problem: a few characters at write time against an unrecoverable loss afterwards.

## Shape

- A citation syntax for joint support, in `references/obsidian-conventions.md` beside the `[[raw/…]]` rules, and in the evidence contract, where Precondition 3 already governs how a claim names its support.
- A way to cite a page **as support**, distinct from a navigational link, so an inherited claim records what it inherited from. `see-also` carries navigation; derived support needs its own mark.
- Then the mechanical half: `evidence-lint.py` can already see an assertion line whose only link is a page link. Measure how noisy that is on a real wiki before choosing warning or note.

Do this before G1 extraction rather than after: extraction reads what is written, and the wiki grows every session.

## log
- 2026-09-01T23:04Z created
- 2026-09-01T23:05Z open→doing — claimed by claude (a0d4d94b)
- 2026-09-01T23:08Z doing→done — verify exit 0 @ d822bd5+1
