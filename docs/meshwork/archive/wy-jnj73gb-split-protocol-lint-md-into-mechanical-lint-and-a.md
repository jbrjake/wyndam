---
id: wy-jnj73gb
title: Split protocol-lint.md into mechanical lint and an independent truth audit
status: done
labels: [p1]
verify: exists skills/forging-knowledge-wiki/references/protocol-truth-audit.md
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
needs:
  - "wy-nzn84wn"
seq: 70
created: 2026-08-19T18:00Z
---
The six form checks ran constantly across 25 sessions. The seven epistemic-hygiene checks never ran once — "source-tier" appears exactly once in the whole corpus, describing what a future lint *would* do; "mis-classified", "source-laundering", "out-of-competence" never appear at all.

"Lint" also collapsed from a specified artifact into a self-issued sentence: the protocol requires a report file with Errors/Warnings/Notes where Errors block, and across 25 sessions exactly one log entry uses that format. A check that produces no evidence of having run is indistinguishable from a check that never ran.

Split the verb:

- `protocol-lint.md` keeps only mechanically checkable items, runs every cohort, emits a **file** with all three severity headers even when empty
- new `protocol-truth-audit.md` takes the seven epistemic checks and hard-codes the five properties that distinguished the one audit that worked (S20): fresh context after `/clear`; full end-to-end reads, not grep fragments; a small fixed named batch; an explicit task distinct from authorship; a trigger from outside the writing loop
- **independence is load-bearing** — the audit must be performed by a context that did not author the material
- every `.verify.md` records the commit hash of what it verified; a mismatch is a `STALE-VERIFICATION` warning

Note the `_verification/` directory in the field wiki (208 files, entirely invented) checked quote fidelity written by the same agent, in the same turn, that wrote the claim — and could not catch a character-perfect quote whose surrounding sentence asserts what the source doesn't support.

## log
- 2026-08-19T18:00Z created
- 2026-09-01T19:32Z open→done — verify exit 0 @ 887f1df
