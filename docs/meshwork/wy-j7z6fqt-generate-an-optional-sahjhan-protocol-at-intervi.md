---
id: wy-j7z6fqt
title: Generate an optional sahjhan protocol at interview time
status: blocked
labels: [tier2]
verify: all(exists skills/forging-knowledge-wiki/assets/sahjhan/states.toml, contains skills/forging-knowledge-wiki/references/domain-tuning-interview.md /factual accuracy/)
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-should-sahjhan-enforce-this
relates:
  - wy-1xjybyg
seq: 200
created: 2026-08-19T18:55Z
blocked-reason: "Gated on three open holtz issues. #83 (P1): test/lint gates certify green on non-Python targets - a markdown wiki is one, so gates would report green while checking nothing; shipping onto this manufactures false confidence and is worse than no enforcement. #73: the lens quiz gate is unsatisfiable on external targets and the quiz bank never loads into the vault - a wiki is an external target and the quiz is the highest-value mechanism here. #85/#86: CWD-derived manifest keys let a stray cd permanently trip no_violations with no bounded recovery, and wiki sessions traverse a lot. Unblock when #83 and #73 land; ship Tier 1 (wy-1xjybyg) first regardless."
---
Tier 2 of the two-tier enforcement design. Add an interview question — *"Is this wiki's factual accuracy load-bearing — will you act on what it says?"* — and when the answer is yes, generate a sahjhan protocol alongside the wiki (`states.toml` / `transitions.toml` / `events.toml`), with the ingest cohort and the session as the two bounded units.

Tier 2 buys the three things Tier 1 structurally cannot:

- **unforgeable consultation** — a hook records `artifact_read` as a `restricted` event via HMAC proof the agent cannot forge, because the key lives only in daemon memory. The agent cannot self-report having read a source. This is the precondition that outlives every other fix.
- **enforced audit independence** — a restricted `context_reset` event attests a `/clear` occurred, making "the auditor did not write the material" mechanically checkable. That is the one property separating the single field audit that worked from the twenty that didn't.
- **the quiz** — ask the agent questions about the source it claims to have read. If it glossed without reading, it cannot answer.

**Do not make sahjhan a wyndam dependency.** Wyndam's promise is "scaffold it and hand off", and a wiki about espresso should not require a Rust daemon holding an mlock'd session key. This stays opt-in at interview time.

Blocked on three open holtz issues — see the block reason. The worst of them is #83: lint gates certify green on non-Python targets, and a markdown wiki is one. Shipping onto that defect would reproduce the original catastrophe with a cryptographic receipt attached, which is strictly worse than no enforcement because it manufactures false confidence.

Reciprocal benefit worth remembering: a wiki would be sahjhan's second dogfood target after holtz, and a markdown, non-Python, long-running, open-ended target is precisely the shape that exposes #73 and #83. Fixing them for this use case likely improves sahjhan generally.

Ships after Tier 1 (`wy-1xjybyg`), which is independent and carries no dependency at all.

## log
- 2026-08-19T18:55Z created
- 2026-08-19T18:55Z open→blocked — Gated on three open holtz issues. #83 (P1): test/lint gates certify green on non-Python targets - a markdown wiki is one, so gates would report green while checking nothing; shipping onto this manufactures false confidence and is worse than no enforcement. #73: the lens quiz gate is unsatisfiable on external targets and the quiz bank never loads into the vault - a wiki is an external target and the quiz is the highest-value mechanism here. #85/#86: CWD-derived manifest keys let a stray cd permanently trip no_violations with no bounded recovery, and wiki sessions traverse a lot. Unblock when #83 and #73 land; ship Tier 1 (wy-1xjybyg) first regardless.
