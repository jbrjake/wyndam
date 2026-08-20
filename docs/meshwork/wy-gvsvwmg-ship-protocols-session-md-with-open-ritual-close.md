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
handoff: |
  Three tasks closed this session: wy-ybc3qmp (0beb5b2), wy-pwd849c
  (f9476b3), wy-btnhtvk (82bccf7). Read protocol-evidence.md first — it
  is
  protocol #7 and everything checks against it.
  
  READ THIS FIRST: tests/test-evidence-lint.sh now exists and is the
  fastest
  way to know you have not broken the enforcement scripts. Run
  `bash tests/test-evidence-lint.sh` (41 assertions) and
  `bash tests/validate-plugin-structure.sh` before and after your edits.
  Neither runs from meshwork's `close` — the DSL's approval-free `run`
  form is
  cargo-only — so running them is on you.
  
  This task is different in kind from the last three. Those edited
  existing
  files; this creates references/protocol-session.md from nothing, and it
  will
  be the EIGHTH protocol, not the seventh. protocol-evidence.md took the
  #7
  slot in 5648df6. Anywhere you would write "seventh", check first — the
  Operating protocols table in schema-template.md currently has seven rows
  (evidence, ingest, query, grow, lint, source-quality, page-types) and
  the
  post-instantiation checklist at schema-template.md:162 asserts "all
  seven
  rows in the same order". Adding session.md as the first row means
  updating
  that checklist number too, or you ship a template whose own checklist
  fails.
  
  Shape to copy: every protocol-*.md file has the same skeleton —
  Contents,
  "When to load this file", "Substitution markers" table, TEMPLATE START /
  ~~~~markdown fence / TEMPLATE END, "Notes for future maintainers".
  Follow it
  exactly; validate-plugin-structure.sh requires a '## Contents' TOC on
  any
  reference over 100 lines, and you will need to add "protocol-session.md"
  to
  its required_refs list at tests/validate-plugin-structure.sh:105.
  
  Substitution markers you will likely need: {{DOMAIN_NAME}} at minimum.
  If
  you want a push-cadence knob, that is a new interview question and means
  touching domain-tuning-interview.md and SKILL.md's substitution loop —
  see
  schema-template.md's "Notes for future maintainers" for the four-step
  checklist on adding a marker. Consider hardcoding instead; the field
  lesson is that `git push` ran ONCE in 25 sessions, which argues for
  "push
  on every close" as a fixed rule rather than a posture the user can
  lower.
  
  Watch the size budget. Jon interrupted an earlier session with 'SKILLS
  NEED
  TO BE CONCISE'. The task brief lists four sub-parts with a lot of
  detail;
  that is the spec, not the prose budget. protocol-ingest.md is 138 lines
  and
  protocol-grow.md is 148 — land in that range, not above.
  
  One design note worth carrying: the hard rule at the end of the brief
  ("never persist wiki state to a store outside it") is the load-bearing
  part.
  The field failure was durable conclusions written to Claude Code's
  memory/
  directory in 9-12 of 25 sessions — outside the wiki, outside git,
  invisible
  to every other tool. State that rule where a session actually feels the
  pull
  to break it, which is the CLOSE ritual, not a footer.
  
  Not done and deliberately left: NEGATION_RE and RATIONALIZATION_RE were
  not
  widened. Both phrase lists are tuned for low false positives; see the
  comment on wy-btnhtvk for why widening without real wiki prose to test
  against is a bad trade. If either should grow, file it as its own task.
  
  Also open and unclaimed: wy-mfkr7fc, filed this session. The meshwork
  shim
  had been tagging every agent session's work with Jon's name (it guarded
  on
  $CLAUDE_CODE_BRIDGE_SESSION_ID, which is set in no Claude Code session;
  the
  real variable is $CLAUDE_CODE_SESSION_ID). Fixed in bc51300, but eight
  archived P0 tasks still record Jon as having claimed and closed work an
  agent did. Rewriting closed records is Jon's call, not a mechanical fix.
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
