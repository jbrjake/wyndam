---
id: wy-gvsvwmg
title: Ship protocols/session.md with open ritual, close ritual, and STATE.md
status: open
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
