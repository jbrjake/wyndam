---
id: wy-ybc3qmp
title: Require a declared search for negative claims and reword the grow stop condition
labels: [p1]
verify: "all(contains skills/forging-knowledge-wiki/references/protocol-grow.md /the query set is exhausted/, contains skills/forging-knowledge-wiki/references/protocol-grow.md /never governs/, contains skills/forging-knowledge-wiki/references/seed-research-techniques.md /query set is exhausted/)"
docs:
  - skills/forging-knowledge-wiki/references/protocol-evidence.md#§-the-six-preconditions
needs:
  - "wy-k2dvfsj"
seq: 35
status: done
created: 2026-08-19T19:10Z
---
Precondition 6, plus the file edit it implies. Unrepresented in this store.

A negative or closing claim — "no evidence that X", "this pathway is retired", "the topic is adequately covered" — may not be written from search exhaustion alone. It requires (a) a `## Search declared` block recording what was searched and, the load-bearing part, **which categories were not searched and would change the answer**; and (b) human confirmation **regardless of growth posture**. `autonomous` does not license autonomous negatives. Until both hold the state is `OPEN`, never `RETIRED` or `RULED OUT`.

Separately, `protocol-grow.md:101` currently ends a run when "three consecutive WebSearches return only sources already cited — signal that the topic is adequately covered." That is a claim about the world derived from the model's own query set. Reword to **"the query set is exhausted"** — a fact about the search.

Provenance: the deployed wiki retired an entire exposure pathway on this error, on 2026-06-11 — *after* the May binding rules were already in force. Five pages had to be walked back from RETIRED to OPEN. Absence of evidence is the one class of claim where the model's blind spot *is* the claim.

## log
- 2026-08-19T19:10Z created
- 2026-08-20T11:05Z open→doing — claimed by claude (2776bb40)
- 2026-08-20T11:08Z doing→done — verify exit 0 @ 0beb5b2+1

## comments
- 2026-08-20T11:09Z [claude (2776bb40)] Shipped in 0beb5b2. Half of this task had already landed with the P0
  evidence contract: protocol-evidence.md P6 (and its verbatim copy in
  schema-template.md) already stated the declared-search rule, the
  what-was-not-searched requirement, and "autonomous does not license
  autonomous negatives"; assets/evidence-lint.py already ERRORs on a page
  matching NEGATION_RE with no "## Search declared" block.
  
  What this commit added:
  
  - protocol-grow.md "Active configuration" — the carve-out, stated where
    the {{GROWTH_POSTURE}} branch is defined so steps 1 and 4 can't be read
    without it. A negative claim halts for human confirmation in every
    posture and ships only with a "## Search declared" block.
  - protocol-grow.md step 7 — stop condition reworded from "signal that the
    topic is adequately covered at the current depth" to "the query set is
    exhausted", with a pointer to the P6 route.
  - seed-research-techniques.md:65 — carried the identical defect in its own
    "When to stop" list, unmentioned in the task brief. Found by grepping
    "adequately covered" repo-wide; reworded to match. Worth noting that the
    original phrasing had propagated to two files, which is the argument for
    the grep rather than for trusting the brief's file list.
  
  The original verify (contains protocol-grow.md /query set/) was green
  before any work — line 103's "Do not pad the query set with
  model-generated synonyms" already satisfied it. Replaced with a
  three-clause all(...) over strings that were absent at HEAD; confirmed
  red-before by grepping git show HEAD.
