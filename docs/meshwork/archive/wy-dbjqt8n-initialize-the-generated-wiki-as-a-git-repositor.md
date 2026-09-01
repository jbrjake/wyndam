---
id: wy-dbjqt8n
title: Initialize the generated wiki as a git repository at bootstrap
status: done
labels: [p1]
discovered-from: wy-gvsvwmg
verify: contains skills/forging-knowledge-wiki/SKILL.md /git init/
docs:
  - docs/reviews/2026-08-19-field-lessons.md#§-the-five-structural-gaps
seq: 65
created: 2026-09-01T19:05Z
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
- 2026-09-01T19:21Z open→done — verify exit 0 @ 7e490b4
