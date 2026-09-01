# Truth-audit protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)
- [Notes for future maintainers](#notes-for-future-maintainers)

## When to load this file

Load this file at SKILL.md generation step 3 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/truth-audit.md`. It is the other half of the split described in [`protocol-lint.md`](protocol-lint.md): lint checks **form** and runs inside the writing loop every cohort; this protocol checks **truth** and may only be run by a context that did not write the material. The master schema lives in [`references/schema-template.md`](schema-template.md), which lists this file in its Operating protocols table.

## Substitution markers

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used here in the protocol's title line. | 3 |

The batch size (five pages) is **not** a marker and must not become one. "A small fixed named batch" is one of the five properties below; a batch the interview can size is a batch a later session can argue with.

## TEMPLATE START

~~~~markdown
# Truth-audit protocol — {{DOMAIN_NAME}}

## Contents

- [What this protocol is for](#what-this-protocol-is-for)
- [The five properties](#the-five-properties)
- [Triggers](#triggers)
- [The seven checks](#the-seven-checks)
- [The audit record](#the-audit-record)
- [Output format](#output-format)
- [Worked example: one batch](#worked-example-one-batch)

## What this protocol is for

`protocols/lint.md` asks whether the wiki is *well-formed*: sizes, links, orphans, canonical spelling, and the mechanical evidence contract. Everything it checks, `scripts/evidence-lint.py` can decide without judgment.

This protocol asks the different question: **is the wiki right?** Whether a source actually supports the claim attached to it, whether a declared tier survives contact with what is cited, whether a citation chain terminates somewhere discredited. No script decides those. They are reading, and reading is what gets skipped.

The split exists because measurement showed the two verbs cannot share a protocol. Over 25 sessions of a real wiki, the six form checks ran constantly and the seven truth checks below ran **zero** times — they were in the file, under a heading, and the writing loop never once reached them. A check that costs a full read and blocks the work in front of you loses to a check that costs a grep, every time, unless it is triggered from somewhere else.

## The five properties

One audit in that corpus worked. It differed structurally, in five ways, and all five are load-bearing. An audit missing any of them is not an audit and may not be recorded as one.

1. **Fresh context.** `/clear` first. The audit begins with no memory of writing anything.
2. **Full end-to-end reads.** Read the page, then read the cited artifact, both start to finish. Grep confirms a string is present; it cannot see the sentence around it.
3. **A small fixed named batch.** Five pages. Name them in writing before the first read, and audit exactly those — not the four that turned out interesting, not a sixth that looked suspicious. Note the sixth for the next batch.
4. **An explicit task distinct from authorship.** The session's objective is "audit batch X", not "grow the wiki, and check as you go".
5. **A trigger from outside the writing loop.** See [Triggers](#triggers). Never fire this protocol from `protocols/grow.md` or from a cohort close.

**Independence is the one that carries the others.** Never audit material your own context wrote. A verification produced by the writer, in the writing turn, verifies nothing — the field wiki had 208 such files, checking that a quoted string appeared in the source, sitting beside claims the source did not support. Quote fidelity is already mechanical (`scripts/evidence-lint.py` greps every quote). What a fresh reader adds is the part a grep structurally cannot: whether the surrounding sentence is entailed by what was quoted.

## Triggers

Fire this protocol only from outside the writing loop:

- **The user asks for an audit.**
- **A fresh session picks up a stale record.** `protocols/lint.md` reports every `STALE-VERIFICATION` warning at each cohort. Those warnings are a queue for the *next* session, not work for the current one. A session that authored a page does not clear that page's warning.
- **A cadence** — after roughly every four cohorts, or weekly on an active wiki, whichever comes first. Open a fresh session for it.

If you are in a session that has written to `wiki/` since its last `/clear`, you are inside the writing loop. Record what should be audited, put it in `STATE.md` under Next action, and close. Do not audit.

## The seven checks

Run all seven against every page in the batch. Each check ends in a verdict of `pass`, `fail`, or `n/a`, and a `fail` names a locus.

- **Load-bearing claims on single tier-3 sources.** A claim other pages depend on, sourced only from a use-with-attribution tier source, with no corroborating tier ≤2 source. Find via page frontmatter `source-tier ≥ 3` AND `single-source: true` AND another wiki page links to this page's claim. The fix is usually to acquire a corroborating source, not to delete the claim.
- **Pages with no primary sources at all.** The page's `sources` frontmatter contains only secondary or tertiary refs. The wiki may be summarizing summaries — a known reliability failure mode.
- **Mis-classified `source-tier` frontmatter.** The page declares `source-tier: 1` but its `sources` list contains a tabloid article, blog post, or press release. Re-run the `protocols/source-quality.md` two-pass acceptance gate against each cited source. Never auto-correct the tier: the wrong tier is the signal that the page was misjudged, and silently fixing it erases the evidence.
- **Source-laundering chain detection.** Page X cites source Y; Y cites Z; Z is tier-4 or rejected. Walk the citation chain in `raw/` for two hops and check whether the deepest source would survive the acceptance gate.
- **Vocabulary drift toward known propaganda framings.** On contested topics, flag euphemism and agentless construction: "alleged" where a court ruling exists, "mistakes were made" where the active voice would name an actor, "enhanced interrogation" where "torture" is the established term.
- **Indie-source rejection re-evaluation.** A tier-1 generalist source cited for a narrow technical claim a tier-2 specialist covers better. Re-evaluate under `protocols/source-quality.md` Part 6. The fix is a source swap, not a content edit.
- **Tier-1-out-of-competence detection.** A peer-reviewed paper or journal editorial cited for a claim outside its discipline — a medical editorial cited for a software engineering practice. Downgrade the effective tier and seek a domain-appropriate source.

**Every finding is flag-only.** This protocol may not edit `wiki/`. An auditor that fixes what it finds has authored the material, and the next audit of that page is no longer independent.

## The audit record

One record per audited page, written to `notes/verify/<page-slug>.verify.md`. It lives under `notes/` because it is model-authored commentary and is never citable.

```markdown
---
verifies: wiki/concepts/pre-infusion.md
verified-commit: 3f9a1c2e8b7d4a6f5c0e9b2d1a8f7c3e6d5b4a90
audited: 2026-09-01
auditor: fresh session, did not author this page
batch: 2026-09-01-a
---

| Check | Verdict | Evidence |
| --- | --- | --- |
| load-bearing tier-3 | pass | sole source is `raw/rao-2020.pdf`, tier 2 |
| no primary sources | pass | `raw/rao-2020.pdf` is primary |
| mis-classified tier | fail | declares `source-tier: 1`; `raw/vendor-pr.html` is a press release |
| source laundering | n/a | chain terminates in one hop |
| propaganda framing | pass | — |
| indie re-evaluation | pass | — |
| out of competence | pass | — |
```

`verified-commit` is the commit hash of the page **as read**, taken with `git log -1 --format=%H -- <page>` before the audit begins. It is what lets the record expire: `scripts/evidence-lint.py` compares it against the page's current last commit at every lint run and raises `STALE-VERIFICATION` on a mismatch. A record with no hash cannot go stale, so it never expires — the script treats a missing `verified-commit` as an Error.

That hash also puts a floor under independence. Nothing can stamp the hash of the commit it is itself part of, so a record written in the same turn as its page is stale from birth — the 208 same-turn verification files in the field wiki would every one of them have been born stale. The floor is not the rule: whether the auditing context authored the page is **`[norm — not enforced]`**, because two commits from one session look exactly like two commits from two.

## Output format

The batch report is a file — `notes/audits/<batch>.md` — not a sentence in the chat. It carries all three severity headers **even when empty**, for the same reason lint does: a check that produces no evidence of having run is indistinguishable from a check that never ran.

- **Errors** — mis-classified tier, source-laundering chains, propaganda framings. Growth on the affected pages stops until the user rules on them.
- **Warnings** — load-bearing tier-3 claims, pages with no primary sources, out-of-competence citations, indie re-evaluations.
- **Notes** — everything checked and clean, named page by page. This is the section that proves the batch ran.

Append one line to the current log period (`log/YYYY-MM.md`): `## [YYYY-MM-DD HH:MM] truth-audit | batch <name> | <n> pages, <e> errors, <w> warnings`. Then surface the Errors to the user and stop. Do not fix, and do not roll into a grow run.

## Worked example: one batch

Lint has been reporting two `STALE-VERIFICATION` warnings for three cohorts. A new session opens, reads `STATE.md`, and finds "Next action: audit batch 2026-09-01-a".

The session names the batch first: the two stale pages plus the three oldest pages with no record at all. Five, written down, before any file is opened.

For each page it takes `git log -1 --format=%H`, reads the page end to end, then reads every artifact in `sources:` end to end. Four pages pass all seven checks. The fifth, `wiki/people/jane-doe.md`, declares `source-tier: 1` and cites a press release — check 3 fails, and check 4 then finds the press release is what a second page's claim ultimately rests on.

Five `.verify.md` records are written to `notes/verify/`, each stamped with the hash of the page it read. `notes/audits/2026-09-01-a.md` carries one Error (the mis-classified tier, with the laundering chain under it), no Warnings, and four Notes naming the clean pages. One line lands in the current log period. The session surfaces the Error and closes per `protocols/session.md`.

It does not correct the tier. Correcting it is authorship, and the page will need an independent audit again afterward — which is why the fix belongs to a different session, and why that session's commit will make this record stale on purpose.
~~~~

## TEMPLATE END

## Notes for future maintainers

The seven checks are copied from the pre-split `protocol-lint.md`, near-verbatim, and they are what makes a wyndam wiki more than a content cache. They are not the fragile part. The fragile part is the five properties, and specifically the fifth: the moment a cohort close is allowed to invoke this protocol, the audit is inside the writing loop again and the measurement that motivated the split reproduces itself.

The batch size is deliberately not a substitution marker, on the same argument as the push cadence in [`protocol-session.md`](protocol-session.md): a knob is how a fixed step becomes an optional one.

`STALE-VERIFICATION` and the two record-shape Errors are enforced in `assets/evidence-lint.py` (`check_verifications`), not merely stated here. That is on purpose — this whole protocol exists because a truth check written only in prose ran zero times in 25 sessions. Prose could not keep the audit honest, so the part of it that *is* mechanical — did the record name what it read, has the page moved since, was the record committed by the same turn — is code.
