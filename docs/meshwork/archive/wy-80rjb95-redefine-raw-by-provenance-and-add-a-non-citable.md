---
id: wy-80rjb95
title: Redefine raw/ by provenance and add a non-citable notes/
status: done
labels: [p0]
verify: contains skills/forging-knowledge-wiki/references/schema-template.md /If you wrote it, it is not raw/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-central-defect-the-evidence-layer-was-forged
needs:
  - "wy-k2dvfsj"
seq: 20
created: 2026-08-19T18:00Z
---
Edit `schema-template.md` and `protocol-ingest.md` so `raw/` is defined by **provenance, not location**: only bytes that came from outside the model — over the network or from the user — plus deterministic tool extracts of those bytes.

- model-authored commentary moves to `notes/`, which may never appear in a `sources:` field
- a page's `sources:` may name only files under `raw/`
- add the rule *"If you wrote it, it is not raw"* to the generated `CLAUDE.md`

Measured state of the deployed wiki: of 1,363 `[[raw/…]]` citations, 1,191 (87.4%) resolve to a model-authored `.md`. The split is what makes the forgery nameable — today "I wrote a curated note" and "I downloaded the paper" produce indistinguishable disk states.

Necessary but not sufficient on its own; the sibling-artifact and quote-grep checks are what give it teeth.

## log
- 2026-08-19T18:00Z created
- 2026-08-19T19:38Z open→doing — claimed by Jon Rubin
- 2026-08-19T19:39Z doing→done — verify exit 0 @ 5648df6+4
