---
id: wy-gvsvwmg
title: Ship protocols/session.md with open ritual, close ritual, and STATE.md
status: done
labels: [p1]
verify: exists skills/forging-knowledge-wiki/references/protocol-session.md
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-punchlist
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 60
created: 2026-08-19T18:00Z
---
The word "handoff" appears in none of the twelve reference files. Neither does "session start", "resume", or any lifecycle notion — yet the field wiki was built across 25 total context wipes. Everything that carried state was invented under duress, including durable conclusions written to Claude Code's own `memory/` directory in 9–12 of 25 sessions: outside the wiki, outside git, invisible to every other tool.

State fragmented across at least seven stores. Orientation cost 3–34 tool calls per session and did not improve over six weeks. 68 commits sat unpushed; `git push` ran exactly once across 25 sessions.

Ship as a seventh protocol, first row of the Operating-protocols dispatch table:

- **Open (before any write):** read `CLAUDE.md`; read `STATE.md`; read last 20 lines of the current log period; `git status` and report uncommitted work; restate the objective in one sentence and name the protocol about to run
- **Close (self-triggered, not on request):** update `STATE.md` — bounded, overwritten, ≤150 lines: objective / what landed / what is half-done and where / open questions / next action; commit; **push**; append one log line; assert a clean tree and an empty `git log origin/main..HEAD`
- **Crash recovery:** write `IN_PROGRESS: <unit-id>` before a unit's writes, clear it on the completing commit; open ritual checks for a dangling marker first
- **Hard rule:** *"Durable knowledge lives in the wiki directory. Never persist wiki state to a store outside it."*

## log
- 2026-08-19T18:00Z created
- 2026-09-01T19:04Z open→done — verify exit 0 @ 147f54a

## comments
- 2026-09-01T19:05Z [claude (d6ba8fc0)] Shipped in 147f54a as the EIGHTH protocol, not the seventh the brief said — protocol-evidence.md took the #7 slot in 5648df6. schema-template.md's post-instantiation checklist now reads "all eight rows … protocols/session.md first"; SKILL.md's counts went 13→14 references and 7→8 protocols.
  
  Two decisions worth keeping:
  
  1. STATE.md's bound is enforced, not asserted. evidence-lint.py gained STATE_ERROR_LINES = 150 and added STATE.md to both ROOT_FILES and RATIONALIZATION_FILES. The tripwire inclusion is the less obvious half: a skipped step rationalized into the handoff is read as settled by every session that opens after it, and no PreToolUse gate watches a root file. The comparison is strict (`n > 150`) because the spec is "at most 150", unlike the page ceilings which are stated as "Error at 600" and use `>=`.
  
  2. Push cadence is hardcoded rather than a substitution marker, per the brief's argument. The field wiki did not push because pushing was nobody's step; a posture knob is how "every close" becomes "when it seems worth it".
  
  Discovered while writing the close ritual and filed as wy-dbjqt8n: the generator never runs `git init`, so the commit/push/assert steps have no repo to run against on a fresh wiki. protocol-session.md's failure handling patches it; the bootstrap should fix it.
  
  Not done: `protocols/session.md` is not yet referenced from protocol-ingest.md, protocol-grow.md or protocol-query.md — those protocols still describe their own log-appending without pointing at the close ritual that also appends one. Whether a session close and an ingest both writing to log.md is duplication or correct redundancy is a real question, deliberately left open rather than guessed at.
