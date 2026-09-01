# Session protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)
- [Notes for future maintainers](#notes-for-future-maintainers)

## When to load this file

Load this file at SKILL.md generation step 3 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/session.md` and becomes the **first row** of the Operating protocols table in `<wiki>/CLAUDE.md`: it runs before whichever protocol the session is actually here for, and again at the end. Where `protocols/evidence.md` governs what may enter a page, this one governs what survives a context wipe. The master schema lives in [`references/schema-template.md`](schema-template.md), which declares `STATE.md` in its Directory contract.

## Substitution markers

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used here in the protocol's title line. | 3 |

The push cadence is deliberately **not** a marker — see Notes for future maintainers.

## TEMPLATE START

~~~~markdown
# Session protocol — {{DOMAIN_NAME}}

## Contents

- [When this protocol applies](#when-this-protocol-applies)
- [Open ritual](#open-ritual)
- [STATE.md](#statemd)
- [Crash recovery](#crash-recovery)
- [Close ritual](#close-ritual)
- [Failure handling](#failure-handling)

## When this protocol applies

Twice per session, always, without being asked:

- **Open** — at the very start, before any read of `wiki/` and before any write.
- **Close** — when the unit of work finishes, when the user says anything that ends the session, or when you notice context running short. **Self-triggered.** Waiting to be told to close is how a session's work is lost.

This wiki is built across context wipes. What a future session knows about this one, it knows from `STATE.md`, `log/`, and the git history. Nothing else survives.

## Open ritual

Six steps, in order. Do not start on the objective partway through them.

1. **Check for a dangling crash marker.** Grep `STATE.md` for `IN_PROGRESS:`. If one is there, the last session died mid-unit — go to Crash recovery before anything else.
2. **Read `CLAUDE.md` in full.** The evidence contract binds this session, and it is read, not recalled.
3. **Read `STATE.md` in full.** It is under 150 lines by construction, so there is no excuse to skim it.
4. **Read the last 20 lines of the newest `log/YYYY-MM.md`** — the current period. `log.md` is the index of periods and carries no entries.
5. **Report the repo state.** Run `git status --short` and `git log origin/main..HEAD --oneline`, and say plainly what is uncommitted and what is unpushed. Do not silently tidy either one: a dirty tree at open is evidence about the previous session, and the user may want to see it before it disappears.
6. **Restate the objective in one sentence and name the protocol you are about to run.** *"Objective: add three pages on pre-infusion. Running `protocols/grow.md`."* If you cannot write that sentence from steps 2–4, the state files failed — say so and ask, rather than inventing an objective.

Orientation ends when step 6 is written. In the field this cost between 3 and 34 tool calls per session and never got cheaper over six weeks, because nothing told a new session where to look.

## STATE.md

One file at the wiki root: **bounded, overwritten, never appended to.** Ceiling **150 lines**, enforced by `scripts/evidence-lint.py`.

```
# STATE

Updated: YYYY-MM-DD HH:MM

## Objective
<one or two sentences — the work in flight, not the wiki's purpose>

## What landed
<bullets, newest first; each names its commit>

## Half-done, and where
<bullets; each names the file and what remains. Empty is a valid answer.>

## Open questions
<bullets; what a future session must not silently decide for itself>

## Next action
<one imperative sentence: the first thing the next session should do>
```

It is a handoff, not a history — `log/` is the history and git is the record. When a section outlives its usefulness, **delete those lines**. An overwritten file that gets edited like an append-only one becomes the thing it was meant to prevent.

## Crash recovery

Before the first write of a unit of work, add one line to `STATE.md`:

```
IN_PROGRESS: <unit-id> — <what is being written, and where>
```

Clear it in the same commit that completes the unit. A marker still present at the next open means the previous session died between its first write and its commit.

To recover: run `git status --short` for partial writes, then reconcile them against what the marker says was in flight. The usual damage is a page written with no `index.md` entry, or the reverse. Fix the asymmetry, clear the marker, and only then start the new objective. **Never begin new work on top of an uncleared marker.**

## Close ritual

Self-triggered. Six steps, in order, and step 6 is not optional:

1. **Update `STATE.md`** — all five sections rewritten, under 150 lines.
2. **Clear the `IN_PROGRESS:` marker** if one is set.
3. **Commit.** The message names the operation and the pages touched.
4. **Push.** Every close, no exceptions. No posture lowers this.
5. **Append one line to the current log period** (`log/YYYY-MM.md`, created with its `log.md` index line if this is the month's first entry): `## [YYYY-MM-DD HH:MM] session | <objective> | <what landed>`.
6. **Assert it, by running the commands:** `git status --porcelain` is empty and `git log origin/main..HEAD` is empty. Paste both results. A close that reports success without running them is not a close.

**Hard rule — durable knowledge lives in the wiki directory. Never persist wiki state to a store outside it.**

No conclusions in your own memory files, no state in a scratch directory, no handoff pasted into a chat you assume the next session can see. If it matters after this session it goes in `STATE.md`, `log/YYYY-MM.md`, `frontiers.md`, or a page — inside the wiki, inside git, pushed. The rule sits here because here is where the pressure to break it is felt: the end of a long session, when a scratchpad is quicker. In the field, durable conclusions went to the agent's own memory directory in 9–12 of 25 sessions — outside the wiki, outside git, invisible to every other tool that ever opened the project.

Push belongs to the same failure. Across those 25 sessions `git push` ran exactly once while 68 commits sat on a local branch. A commit that is not pushed is one disk failure away from never having happened.

## Failure handling

- **Push rejected (non-fast-forward).** Fetch, rebase, push again. Do not close with unpushed commits and do not report the close complete — an unpushed close is a failed close.
- **Not a git repository yet.** The bootstrap initializes one, so this means it failed or the wiki predates that. Run `git init -b main` and commit the tree at this close, then tell the user a remote is needed — until there is one, the wiki's whole history is on one disk.
- **No git remote configured.** Say so at open, once. Step 4 and step 6's push assertion become "no remote"; the rest of the ritual is unchanged.
- **`STATE.md` missing.** Treat it as a first session: write it from the skeleton above, note the absence in the log line, carry on.
- **`STATE.md` over the ceiling at close.** Cut it, do not rotate it. Content worth keeping goes to the current log period or a page; the rest was already stale.
- **Context running out mid-unit.** Close early. A close whose "Half-done, and where" section is filled in beats a session that ends with the work living only in a transcript.
~~~~

## TEMPLATE END

## Notes for future maintainers

`STATE.md`'s 150-line ceiling is enforced in `assets/evidence-lint.py` (`STATE_ERROR_LINES`), not merely stated here, and the same file is scanned by the anti-rationalization tripwire — a skipped step narrated into the handoff propagates to every session that reads it afterward. Both have to be mechanical: every append-only artifact measured in the field drifted one to two orders of magnitude past its spec, and the spec was prose every time. A bounded file whose bound is only prose is an append-only file with a comment on top.

The push cadence is hardcoded rather than exposed as a substitution marker, deliberately. Making it a posture the interview could lower would recreate the failure it exists to fix: the field wiki did not push because pushing was nobody's step, and a knob is how "every close" becomes "when it seems worth it".

The hard rule about persisting state outside the wiki lives inside the close ritual rather than in a footer, for the same reason the skip-a-step tripwire sits directly under the evidence contract in `schema-template.md` — a rule is read where the pressure to break it is felt.
