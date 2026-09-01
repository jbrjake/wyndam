---
id: wy-dbjqt8n
title: Initialize the generated wiki as a git repository at bootstrap
status: open
labels: [p1]
discovered-from: wy-gvsvwmg
verify: contains skills/forging-knowledge-wiki/SKILL.md /git init/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 65
created: 2026-09-01T19:05Z
handoff: |
  Filed this session while writing protocol-session.md (147f54a), which is
  why it
  is seq 65 and sits ahead of the P1 truth-audit split. Read that commit
  first —
  the close ritual it ships is the thing this task makes runnable.
  
  Verify is red now and stays red until SKILL.md itself says `git init`:
  `contains skills/forging-knowledge-wiki/SKILL.md /git init/`. Confirmed
  by grep
  that neither SKILL.md nor schema-template.md contains the string "git"
  at all.
  
  Run `bash tests/test-evidence-lint.sh` (43 assertions) and
  `bash tests/validate-plugin-structure.sh` before and after. Neither runs
  from
  meshwork's close, so running them is on you. Both were green at 147f54a.
  
  Where the edit lands: SKILL.md's generation phase is a numbered list,
  steps 1-10
  under "## Generation phase (step 11)". Step 6 is the `mkdir -p`, step 8
  writes
  the three `.gitkeep` files, step 9 writes index/log/STATE. The natural
  slot is a
  new step after 8 — but note the whole phase is prose the model
  follows, so
  adding a step means also touching the "How it works at a glance" flow
  diagram
  near the top and the worked example's Generation bullet (line ~167),
  which
  enumerates the phase. Both drifted before; the counts in SKILL.md are
  load-
  bearing and validate-plugin-structure.sh does not check them.
  
  The nesting case is the one to get right: if the target dir is already
  inside a
  repo, `git init` creates a nested repo that git will silently ignore on
  the
  parent's `add`. Detect with `git rev-parse --show-toplevel` from the
  target and
  report which repo the wiki joined rather than initializing.
  
  Do NOT make this a substitution marker or an interview question. Same
  argument
  as the push cadence in protocol-session.md's Notes for future
  maintainers: a
  knob is how a fixed step becomes an optional one, and version control is
  not a
  posture the wiki should be able to decline.
  
  Also open and unclaimed, both filed against this same review: wy-mfkr7fc
  (eight
  archived tasks still record Jon as claiming work an agent did —
  rewriting closed
  records is Jon's call, not a mechanical fix) and wy-jnj73gb, the P1 that
  this
  task jumped.
---

The word "git" appears nowhere in `SKILL.md` or `schema-template.md`, yet the bootstrap writes `.gitkeep` files into `raw/`, `notes/` and `wiki/` — which only mean anything under version control — and `protocols/session.md` (shipped in 147f54a) closes every session with commit, push, and an assertion that `git status --porcelain` and `git log origin/main..HEAD` are both empty.

So the generated wiki's own close ritual does not work on the tree the generator produces. `protocol-session.md`'s failure handling covers it with "Not a git repository yet — run `git init` and commit the tree at the first close", which is a patch over a bootstrap gap, not the fix.

The field evidence is that this is the expensive kind of gap: 68 commits sat on a local branch and `git push` ran once across 25 sessions. A wiki whose first session has to decide whether it is a repo is a wiki that decides late, if ever.

Shape of the work:

- `SKILL.md` generation step 6 (`mkdir -p`) or a new step after step 8's `.gitkeep` writes: `git init`, then an initial commit of the whole tree.
- Ask for a remote at handoff, or state plainly in the handoff message that there is none and what that costs. Do not invent one.
- If the target directory is already inside a git repo, do not nest a second one — detect with `git rev-parse --show-toplevel` and say which repo the wiki joined.
- `protocol-session.md`'s "Not a git repository yet" failure row stays as the recovery path for wikis generated before this lands, but should stop describing the normal case.

## log
- 2026-09-01T19:05Z created
