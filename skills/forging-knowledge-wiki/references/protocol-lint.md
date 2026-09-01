# Lint protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md interview step 11 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/lint.md` and becomes the cheap, mechanical health check the wiki runs to catch size violations, contradictions, orphans, and vocabulary drift. The judgment half — the seven epistemic checks — lives in [`protocol-truth-audit.md`](protocol-truth-audit.md), which runs on a fresh context outside the writing loop. Lint is invoked from `protocols/grow.md` after every cohort and from `protocols/ingest.md` after partial-recovery cleanup; it can also be invoked on demand. The master schema for the host wiki lives in [`references/schema-template.md`](schema-template.md); this file slots underneath it as one of the operational protocols referenced by the Operating protocols table in `<wiki>/CLAUDE.md`.

## Substitution markers

The skill must replace every `{{...}}` marker below with the corresponding interview answer before writing the output. Only the two markers in this table appear in the template; renaming any of them silently will break the cross-check diff in Task 9's validation step.

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used here in the protocol's title line. | 3 |
| `{{COHORT_SIZE}}` | Pages per cohort before lint runs during a grow run. Default 5; lifted from growth posture. Used here in the trigger conditions. | 10 |

## TEMPLATE START

~~~~markdown
# Lint protocol — {{DOMAIN_NAME}}

## Contents

- [When this protocol applies](#when-this-protocol-applies)
- [Run the script first](#run-the-script-first)
- [Check 1 — size ceilings](#check-1--size-ceilings)
- [What lint finds](#what-lint-finds)
- [What lint does not check](#what-lint-does-not-check)
- [Output format](#output-format)
- [Auto-fix vs flag-for-human](#auto-fix-vs-flag-for-human)
- [Worked example: a cohort lint run](#worked-example-a-cohort-lint-run)

## When this protocol applies

Three triggers fire this protocol:

- After every cohort during grow runs (every {{COHORT_SIZE}} pages). Lint failures block the next cohort from starting.
- On demand from the user — phrases like "lint the wiki", "check for issues", "audit".
- Periodically — recommended weekly for active wikis. A scheduled lint catches drift that accumulates between explicit triggers.

## Run the script first

Every lint run begins with:

```sh
python3 scripts/evidence-lint.py
```

It enforces the evidence contract mechanically: quote-grep against the cited artifact, ungrounded-raw detection, `sources:` resolution, sidecar `bytes`/`sha256` integrity, full-path link resolution, locus bounds, surviving `NEEDS-FETCH` markers, the `## Search declared` requirement on negative claims, the banned-phrase tripwire on unilateral scope reductions (in `wiki/` pages, `log.md`, `frontiers.md`, and `STATE.md`), the audit records under `notes/verify/` (they must name a real page and the commit they read it at; a page that has moved since is a `STALE-VERIFICATION`), the size ceilings below, the bounds on the `CLAUDE.md` vocabulary table, the `raw/` filename cap, and claims resting on an unmarked page link. A non-zero exit means Errors, and Errors block the next cohort.

Paste its output into the lint report verbatim. **Do not restate its checks in prose, and never record a check as passed that the script did not run** — a check that produces no evidence of having run is indistinguishable from a check that never ran. `scripts/evidence-gate.py` runs the same checks as a `PreToolUse` hook, so a page that fails them is refused at write time rather than discovered afterward.

The rest of this protocol is the judgment the script cannot exercise.

## Check 1 — size ceilings

Enforced by the script; the numbers are stated here so a human can see them. Runs first, and runs **regardless of growth posture**, as do three more: raw-provenance, orphans, and dangling links. Those four are the posture-independent set — `autonomous` removes the confirmation prompts, it does not remove the structural checks. No posture may skip them, and no continuation instruction may raise a posture into skipping them. A file too big to read is a file that won't be read — once navigating the wiki costs more than going back to source, every other rule in this protocol is silently void.

| Target | Warning | Error |
| --- | --- | --- |
| page in `wiki/` | 400 lines | **Error at 600** — blocks the next cohort; propose a split along existing H2s |
| root file (`index.md`, `log.md`, `frontiers.md`, `CLAUDE.md`, `STATE.md`) and each `log/YYYY-MM.md` | 50 KB | 100 KB |
| `STATE.md` line count | — | **Error above 150 lines** — it is overwritten, not appended to; cut it rather than rotate it |

Target page length is 150 lines. Two structural rules travel with the ceilings, because they are what keep the numbers reachable:

- **`index.md` is regenerated from page frontmatter, never appended to.** If a fact exists only in `index.md`, it is already lost.
- **Cross-page links point at pages, never at `#anchors`.** Anchors turn a later split into `sed` surgery across every inbound link.
- **The log rotates by period, not by threshold.** Entries append to `log/YYYY-MM.md`; `log.md` holds one line per period and nothing else. The path is a function of the date, so no session has to notice a ceiling. An operation entry found in `log.md` is a Warning — move it to the period file it is dated for.

Every append-only artifact drifts the same direction, and the violation is always *more*: measured in the field, a `log.md` specified as one line per operation reached 1.8 MB, and a `CLAUDE.md` loaded into every session reached 49 KB. A ceiling on that file would not have helped, because nothing was watching it; a path that changes every month needs no watching.

## What lint finds

The standard structural checks. Run these against every page in `wiki/` plus `index.md` and `CLAUDE.md`.

- **Contradictions between pages.** Same claim asserted with opposing valences across pages. Detect by grepping for the canonical claim phrase and checking the surrounding sentence's polarity. A contradiction in the wiki must either resolve to one position with a `## Disputed by` section on the loser, or split into two pages with a shared `## Disputed by` cross-link.
- **Stale claims superseded by newer sources.** Page X cites a 2020 paper for claim C, but `raw/` contains a 2024 paper that updates C — flag for human review. Detect by comparing the latest `retrieved` date in `raw/` against the `updated` field on each page.
- **Orphan pages with no inbound links.** Wiki pages no other page references. Either should be linked-to (the orphan covers something genuinely cited from elsewhere and the linker forgot the wikilink) or absorbed/removed (the orphan covers nothing the rest of the wiki cares about).
- **Concepts mentioned ≥3 times across wiki without dedicated page.** Promote to its own page. Detect by tokenizing all wiki pages and counting recurring noun-phrases that lack a `wiki/.../<phrase>.md` target.
- **Backlink asymmetries.** Page A links to B but B's see-also doesn't include A. The ingest and grow protocols require reciprocal backlinks; this check catches the cases where the writer skipped the second half. Auto-fixable.
- **Pages substantially edited without their sources being opened.** A page rewritten in a session that never read the artifacts in its `sources:` is a page edited from memory. Warning, and **`[norm — not enforced]`**: nothing on disk records which files a session opened, so this one is the session's own honest answer at close. The Error next to it *is* mechanical — a `sources:` entry resolving to `notes/`, which `scripts/evidence-lint.py` refuses outright.
- **Vocabulary drift away from canonical terms.** Page uses an alias when the `CLAUDE.md` vocabulary table specifies a preferred-spelling. Detect by scanning each page for any alias from the table and confirming the preferred-spelling is what's written. Auto-fixable when the alias is unambiguous.
- **Claims inherited without saying so.** An assertion whose only link is a page link — no artifact on the line, not under a navigation heading — is a claim resting on another claim, and nothing records that it is. Mark it `via [[Page]]` or cite the artifact. The script reports these as one aggregate warning naming the worst pages, not one per line: measured on the field wiki this shape appeared 677 times across 68 of 70 pages, and a per-line report would have been the whole lint. It is also the exact channel by which one fabricated source reached four levels deep while the correction swept only the citers.
- **Vocabulary table growth.** The table is a baseline, not a glossary — a term earns a row at ≥3 pages, 20 rows is the consolidation trigger, and 40 is an Error. Enforced by the script, which at the trigger also names the rows whose term appears on fewer than 3 pages: that list is what consolidation works from. Fold those into their anchors' `aliases-to-rewrite` column rather than deleting them, so the drift check keeps catching the alias.

## What lint does not check

Whether the wiki is **right**. Every check above is mechanical or near-mechanical: a script, a grep, a frontmatter comparison. Whether a source actually supports the claim attached to it is a full read, and it belongs to `protocols/truth-audit.md`, which holds the seven epistemic checks and may only be run by a context that did not author the material.

Do not run those checks here, and do not report them as run. Lint fires every cohort from inside the writing loop, which is exactly the context that cannot audit its own output — measured over 25 sessions, the six form checks ran constantly and the seven truth checks ran zero times while sharing this file with them.

Lint's one job at that boundary is to keep the queue visible: `STALE-VERIFICATION` warnings are reported at every run and cleared by a *later* session, never by the one that made the page stale.

## Output format

A lint report is a **file** — `notes/lint/<YYYY-MM-DD-HHMM>.md` — carrying all three severity headers below **even when every one of them is empty**. Write it every run, including the clean runs. "Lint clean" said in a sentence and filed nowhere is the failure mode this requirement exists to stop: across 25 field sessions exactly one lint entry took this shape, and no lint ever reported a blocking Error.

Sections by severity, in this order:

### Errors (must-fix)

Pages over the 600-line ceiling, root files over 100 KB, contradictions, audit records naming a page that does not exist or carrying no `verified-commit`. The next cohort cannot proceed until these resolve.

```
- `wiki/concepts/pre-infusion.md:## Effects` — contradicts `wiki/concepts/channeling.md:## Causes` on whether pre-infusion reduces channeling. Suggested fix: add a `## Disputed by` section on the loser or split into two pages.
- `notes/verify/jane-doe.verify.md` — no `verified-commit:`. A record with no hash cannot go stale, so it never expires. Suggested fix: re-audit the page and stamp the hash it was read at.
```

### Warnings (should-fix)

Orphan pages, missing concept pages (concepts mentioned ≥3 times without a dedicated page), `STALE-VERIFICATION` records.

```
- `wiki/techniques/bloom-phase.md` — orphan; no inbound links. Suggested fix: link from `wiki/concepts/pre-infusion.md` or absorb the content there.
- `notes/verify/pre-infusion.verify.md` — STALE-VERIFICATION: verified at `3f9a1c2`, page is now at `b71e04d`. Suggested fix: queue the page for the next truth-audit batch. Not for this session if this session moved it.
```

### Notes (consider)

Vocabulary drift toward canonical terms (the simple kind, not propaganda framings), stale-but-not-yet-superseded claims, backlink asymmetries already auto-fixed (logged for the audit trail).

```
- `wiki/techniques/grinder-burrs.md:## Background` — uses "conical" where CLAUDE.md vocabulary specifies "conical-burr" as the preferred-spelling. Auto-fixed.
- `wiki/concepts/channeling.md` — cites a 2020 paper; raw/ has no newer source yet, but the field has moved. No action needed; revisit at next ingest.
```

Each finding cites: `file:section`, what's wrong, suggested fix when not obvious. Paste `scripts/evidence-lint.py`'s own output into the file verbatim; it already emits these three headers, empty ones included. Then append one line to the current log period (`log/YYYY-MM.md`): `## [YYYY-MM-DD HH:MM] lint | <n> errors, <w> warnings | notes/lint/<file>`. The log line points at the report; it does not replace it.

## Auto-fix vs flag-for-human

Two explicit lists govern what lint may rewrite versus what it must surface for review.

**Auto-fix allowed (lint may rewrite without asking):**

- Missing backlinks. Lint adds the see-also entry on the page that was missing the reciprocal link. The auto-fix is logged at Notes severity so the audit trail captures it.
- Missing newly-canonicalized aliases. When `CLAUDE.md` vocabulary specifies a preferred-spelling and a page uses an unambiguous alias, lint rewrites to the preferred-spelling. Ambiguous cases (alias overlaps with another canonical term) drop to flag-only.

**Flag-only — never auto-fix:**

- Contradictions between pages.
- Stale claims superseded by newer sources.
- Everything in `protocols/truth-audit.md`, which lint does not run at all.

The asymmetry is deliberate: structural cleanup (backlinks, canonical spelling) has a clear correct answer; epistemic and editorial choices do not. Auto-fixing the latter would erase the human's chance to notice that the wiki had drifted. Clearing a `STALE-VERIFICATION` warning is the same mistake in the same shape — the warning is cleared by a fresh audit, never by editing the record.

## Worked example: a cohort lint run

A grow run has just written a cohort of {{COHORT_SIZE}} pages. Lint fires.

Standard structural checks find: one orphan (`wiki/techniques/bloom-phase.md` has no inbound links), one backlink asymmetry (`pre-infusion.md` links to `channeling.md` but not vice versa), one vocabulary drift (a page uses `conical` where the canonical spelling is `conical-burr`).

The script also reports one `STALE-VERIFICATION`: this cohort edited `wiki/concepts/pre-infusion.md`, whose audit record was stamped at the previous commit.

The report is written to `notes/lint/2026-09-01-1420.md` as:

- Errors: none — the header is written anyway, with `- none` under it.
- Warnings: the orphan, the stale verification.
- Notes: the backlink asymmetry (auto-fixed, logged for the audit trail), the vocabulary drift (auto-fixed).

The grow protocol pauses at its post-cohort lint check, surfaces the Warnings, and waits for direction before starting the next cohort. The two Notes-severity auto-fixes have already landed on disk by the time the user sees the report.

The stale verification is **not** this session's to clear. This session wrote the page that made it stale; re-auditing its own work is what `protocols/truth-audit.md` exists to prevent. It goes into `STATE.md` under Next action, and a fresh session picks it up.
~~~~

## TEMPLATE END

## Notes for future maintainers

The seven epistemic-hygiene checks that used to live here now live in [`protocol-truth-audit.md`](protocol-truth-audit.md). They were not cut for being unimportant — they are what make a wyndam wiki more than a content cache. They were cut because sharing a file with the cheap checks is what kept them from ever running: over 25 field sessions the six form checks ran constantly and the seven truth checks ran zero times. Do not move them back, and do not add a "quick" epistemic check here because it seems mechanical enough. The test is whether a script can decide it; if a full read is needed, it belongs in the other file.

New checks here declare whether they are auto-fixable or flag-only and slot into a severity bucket. The auto-fix list grows only when a check has an unambiguous correct answer; everything judgment-dependent stays flag-only.
