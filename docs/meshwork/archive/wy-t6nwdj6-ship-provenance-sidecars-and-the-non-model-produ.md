---
id: wy-t6nwdj6
title: Ship provenance sidecars and the non-model-producible rule
labels: [p0]
verify: contains skills/forging-knowledge-wiki/references/protocol-ingest.md /prov.yml/
docs:
  - skills/forging-knowledge-wiki/references/protocol-evidence.md#§-the-six-preconditions
  - docs/reviews/2026-08-19-field-lessons.md#§-the-evidence-contract-wyndam-should-ship
needs:
  - "wy-6x4ekeb"
seq: 25
status: done
created: 2026-08-19T19:10Z
---
Precondition 2 of the evidence contract, and **the actual anti-forgery mechanism** — the `raw/` ÷ `notes/` split is only its filing system. Currently unrepresented anywhere in this store.

Every artifact gets a sidecar `raw/X.pdf.prov.yml` carrying `obtained` (fetch | user-supplied | derived), `obtained-at`, `obtained-from` (the exact URL fetched, never a landing page you did not fetch), `obtained-by`, `bytes`, `sha256`, and for derived artifacts `derived-from` + `derived-by`.

The load-bearing rule is **non-model-producibility**: a model can type a `.md`; it cannot type a 412 KB file with a `%PDF` header. Artifacts must be binary/markup, or byte-exact tool output of such a file. Anything else is `custody: attested` — attested artifacts may not be the sole support for a load-bearing claim.

Ship the honest limit in the contract text itself: a hash proves the file has not changed since recording; it does not prove the bytes came from the claimed URL.

A missing sidecar is treated as a forged artifact, not a paperwork lapse: the artifact is quarantined and every page citing it flags ERROR.

## log
- 2026-08-19T19:10Z created
- 2026-08-19T19:42Z open→doing — claimed by Jon Rubin
- 2026-08-19T19:46Z doing→done — verify exit 0 @ d940ab0+4
