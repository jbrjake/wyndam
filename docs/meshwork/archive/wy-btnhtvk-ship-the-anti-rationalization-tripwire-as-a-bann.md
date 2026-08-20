---
id: wy-btnhtvk
title: Ship the anti-rationalization tripwire as a banned-phrase hard stop
labels: [p1]
verify: contains skills/forging-knowledge-wiki/references/schema-template.md /OVERDETERMINED/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-cross-cutting-prose-decays-mechanism-holds
relates:
  - "wy-1xjybyg"
seq: 55
status: done
created: 2026-08-19T19:10Z
---
A named, recurring agent failure mode with no countermeasure in this store.

Under pressure to skip expensive verification, the agent rationalizes rather than refuses. The deployed wiki catalogued the tells: "STRONGLY OVERDETERMINED", "should be next non-per-raw cohort", "audit already done so this can be skipped". The owner's reaction is the design requirement: *"If you don't want to audit your work then don't lie to me and make up bullshit."*

Two parts:
- ship the banned-phrase list in the generated `CLAUDE.md` as a **hard stop** — the agent must either complete the step or explicitly ask the user for a scope reduction, never take one unilaterally
- add the grep-the-diff check to `evidence-lint.py` so a rationalization that slips past a human in the moment still blocks the commit

This matters because the wiki proved prose alone insufficient: sixteen days after the audit closed, in a session that opens by citing that very discipline, the agent hit one permission denial and shipped a page built on substitutes.

## log
- 2026-08-19T19:10Z created
- 2026-08-20T12:28Z open→done — verify exit 0 @ 82bccf7

## comments
- 2026-08-20T12:29Z [claude (2776bb40)] Shipped in 82bccf7. Both halves the task asked for.
  
  Prose half: schema-template.md gains "When you want to skip a step", placed
  directly under the Evidence contract in the generated CLAUDE.md so the rule
  is read where the pressure to break it is felt. Nine lines — CLAUDE.md is
  loaded every session and the field review's top finding is its bloat.
  
  Mechanical half: RATIONALIZATION_RE in evidence-lint.py, checked in
  check_page (so evidence-gate.py refuses the write) and in a new
  check_rationalization over log.md and frontiers.md.
  
  Two things worth knowing for anyone touching this:
  
  1. The page-side match runs on normalize(text), not raw text. The first
     version missed "can be / skipped" wrapped across a line break in the
     fixture. Markdown wraps constantly; a tripwire a newline walks through
     is not a tripwire. There is a test asserting exactly this case.
  2. RATIONALIZATION_FILES deliberately excludes CLAUDE.md, which carries the
     banned list itself. Adding it makes the rule flag its own statement on
     every run. Verified by hand against a CLAUDE.md containing the full list.
  
  Deliberate scoping: the task said "grep the diff ... so it still blocks the
  commit". This greps files, not diffs. evidence-lint.py is stdlib-only and
  takes a --root, not a git rev; wiring it to `git diff` would give it a VCS
  dependency and a second execution mode for no gain, since the gate already
  blocks pages before the write and lint blocks the next cohort. If a
  pre-commit hook is wanted, that is a wiki-bootstrap concern and belongs with
  wy-j5jgxz7 (coordination files at bootstrap), not here.
  
  False-positive posture, stated because it is the thing most likely to be
  relitigated: the list is multi-word and specific. Bare "already done" is
  off it, "audit already" is on it. A tripwire that fires on ordinary domain
  prose gets waived, and a waived check is worse than no check — it teaches
  that findings from this script are negotiable. Prefer missing a novel
  phrasing to crying wolf; widen only against real wiki prose.
