---
id: wy-ybc3qmp
title: Require a declared search for negative claims and reword the grow stop condition
labels: [p1]
verify: contains skills/forging-knowledge-wiki/references/protocol-grow.md /query set/
docs:
  - skills/forging-knowledge-wiki/references/protocol-evidence.md#§-the-six-preconditions
needs:
  - "wy-k2dvfsj"
seq: 35
status: open
created: 2026-08-19T19:10Z
handoff: |
  P0 is closed — all eight tasks landed in commits f9fe384..fe48484.
  Read skills/forging-knowledge-wiki/references/protocol-evidence.md
  first; it is the new protocol #7 and the other five check against it.
  
  Half of THIS task already shipped with the contract. Precondition 6 in
  protocol-evidence.md (and its verbatim copy in schema-template.md's
  Evidence contract section) already states the declared-search rule,
  what-was-not-searched, and 'autonomous does not license autonomous
  negatives'. assets/evidence-lint.py already ERRORs on a page matching
  NEGATION_RE without a '## Search declared' block — see check_page(),
  and NEGATION_RE at the top for the phrase list to extend.
  
  What is actually left is the file edit the task names second:
  protocol-grow.md step 7's third stop condition still reads 'three
  consecutive WebSearches return only sources already cited in raw/ —
  signal that the topic is adequately covered at the current depth' (now
  around line 92, after the P0 edits shifted it). That is a claim about
  the world derived from the model's own query set. Reword to 'the query
  set is exhausted' — a fact about the search, not about the topic. The
  verify greps protocol-grow.md for 'query set' and is red today.
  
  Also worth adding while there: the human-confirmation half of P6 is
  stated in the contract but nothing in protocol-grow.md routes a negative
  claim to the user regardless of posture. grow.md's step 1 and step 4
  both branch on {{GROWTH_POSTURE}} == autonomous; a negative claim needs
  to bypass that branch.
  
  Watch the size budget — Jon interrupted mid-session with 'SKILLS NEED
  TO BE CONCISE'. Replace a line with a line. protocol-grow.md is 148
  lines and should not grow.
---
Precondition 6, plus the file edit it implies. Unrepresented in this store.

A negative or closing claim — "no evidence that X", "this pathway is retired", "the topic is adequately covered" — may not be written from search exhaustion alone. It requires (a) a `## Search declared` block recording what was searched and, the load-bearing part, **which categories were not searched and would change the answer**; and (b) human confirmation **regardless of growth posture**. `autonomous` does not license autonomous negatives. Until both hold the state is `OPEN`, never `RETIRED` or `RULED OUT`.

Separately, `protocol-grow.md:101` currently ends a run when "three consecutive WebSearches return only sources already cited — signal that the topic is adequately covered." That is a claim about the world derived from the model's own query set. Reword to **"the query set is exhausted"** — a fact about the search.

Provenance: the deployed wiki retired an entire exposure pathway on this error, on 2026-06-11 — *after* the May binding rules were already in force. Five pages had to be walked back from RETIRED to OPEN. Absence of evidence is the one class of claim where the model's blind spot *is* the claim.

## log
- 2026-08-19T19:10Z created
