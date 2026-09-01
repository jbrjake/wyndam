# Lint protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md interview step 11 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/lint.md` and becomes the periodic health check the wiki runs to catch contradictions, orphans, vocabulary drift, and epistemic-hygiene issues. Lint is invoked from `protocols/grow.md` after every cohort and from `protocols/ingest.md` after partial-recovery cleanup; it can also be invoked on demand. The master schema for the host wiki lives in [`references/schema-template.md`](schema-template.md); this file slots underneath it as one of the operational protocols referenced by the Operating protocols table in `<wiki>/CLAUDE.md`.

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
- [Epistemic-hygiene pass](#epistemic-hygiene-pass)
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

It enforces the evidence contract mechanically: quote-grep against the cited artifact, ungrounded-raw detection, `sources:` resolution, sidecar `bytes`/`sha256` integrity, full-path link resolution, locus bounds, surviving `NEEDS-FETCH` markers, the `## Search declared` requirement on negative claims, the banned-phrase tripwire on unilateral scope reductions (in `wiki/` pages, `log.md`, `frontiers.md`, and `STATE.md`), and the size ceilings below. A non-zero exit means Errors, and Errors block the next cohort.

Paste its output into the lint report verbatim. **Do not restate its checks in prose, and never record a check as passed that the script did not run** — a check that produces no evidence of having run is indistinguishable from a check that never ran. `scripts/evidence-gate.py` runs the same checks as a `PreToolUse` hook, so a page that fails them is refused at write time rather than discovered afterward.

The rest of this protocol is the judgment the script cannot exercise.

## Check 1 — size ceilings

Enforced by the script; the numbers are stated here so a human can see them. Runs first, and runs **regardless of growth posture**. `autonomous` removes the confirmation prompts; it does not remove the structural checks. A file too big to read is a file that won't be read — once navigating the wiki costs more than going back to source, every other rule in this protocol is silently void.

| Target | Warning | Error |
| --- | --- | --- |
| page in `wiki/` | 400 lines | **Error at 600** — blocks the next cohort; propose a split along existing H2s |
| root file (`index.md`, `log.md`, `frontiers.md`, `CLAUDE.md`, `STATE.md`) | 50 KB | 100 KB |
| `STATE.md` line count | — | **Error above 150 lines** — it is overwritten, not appended to; cut it rather than rotate it |

Target page length is 150 lines. Two structural rules travel with the ceilings, because they are what keep the numbers reachable:

- **`index.md` is regenerated from page frontmatter, never appended to.** If a fact exists only in `index.md`, it is already lost.
- **Cross-page links point at pages, never at `#anchors`.** Anchors turn a later split into `sed` surgery across every inbound link.

Every append-only artifact drifts the same direction, and the violation is always *more*: measured in the field, a `log.md` specified as one line per operation reached 1.8 MB, and a `CLAUDE.md` loaded into every session reached 49 KB.

## What lint finds

The standard structural checks. Run these against every page in `wiki/` plus `index.md` and `CLAUDE.md`.

- **Contradictions between pages.** Same claim asserted with opposing valences across pages. Detect by grepping for the canonical claim phrase and checking the surrounding sentence's polarity. A contradiction in the wiki must either resolve to one position with a `## Disputed by` section on the loser, or split into two pages with a shared `## Disputed by` cross-link.
- **Stale claims superseded by newer sources.** Page X cites a 2020 paper for claim C, but `raw/` contains a 2024 paper that updates C — flag for human review. Detect by comparing the latest `retrieved` date in `raw/` against the `updated` field on each page.
- **Orphan pages with no inbound links.** Wiki pages no other page references. Either should be linked-to (the orphan covers something genuinely cited from elsewhere and the linker forgot the wikilink) or absorbed/removed (the orphan covers nothing the rest of the wiki cares about).
- **Concepts mentioned ≥3 times across wiki without dedicated page.** Promote to its own page. Detect by tokenizing all wiki pages and counting recurring noun-phrases that lack a `wiki/.../<phrase>.md` target.
- **Backlink asymmetries.** Page A links to B but B's see-also doesn't include A. The ingest and grow protocols require reciprocal backlinks; this check catches the cases where the writer skipped the second half. Auto-fixable.
- **Vocabulary drift away from canonical terms.** Page uses an alias when the `CLAUDE.md` vocabulary table specifies a preferred-spelling. Detect by scanning each page for any alias from the table and confirming the preferred-spelling is what's written. Auto-fixable when the alias is unambiguous.

## Epistemic-hygiene pass

Domain-agnostic but critical. These seven checks separate a knowledge wiki from a content cache. Run them after the standard structural checks.

- **Load-bearing claims on single tier-3 sources.** A claim that other pages depend on, sourced only from a use-with-attribution tier source, with no corroborating tier ≤2 source. Find via: page frontmatter `source-tier ≥ 3` AND `single-source: true` AND another wiki page links to this page's claim. Flag for human; the fix is usually to acquire a corroborating source rather than to delete the claim.
- **Pages with no primary sources at all.** Page's `sources` frontmatter contains only secondary or tertiary refs. The wiki may be summarizing summaries — a known reliability failure mode. Flag for human.
- **Mis-classified `source-tier` frontmatter.** A page declares `source-tier: 1` but its `sources` list contains a Daily Mail article, blog post, or press release. Cross-check the declared tier against the actual sources by re-running the `protocols/source-quality.md` two-pass acceptance gate against each cited source. Flag for human; auto-fixing the tier silently would erase the signal that the page was previously misjudged.
- **Source-laundering chain detection.** Page X cites source Y; Y cites Z; original Z is tier-4 or rejected. The wiki page may be transitively repeating discredited content. Detect by walking the citation chain in `raw/` for two hops and checking whether the deepest source would survive the acceptance gate. Flag for human.
- **Vocabulary drift toward known propaganda framings.** If the domain involves contested topics (politics, history, contested science), flag euphemisms or loaded terms creeping into the wiki's voice. Examples: "alleged" vs "found guilty" when a court ruling exists; passive voice for harmful actions ("mistakes were made") where the active voice would name an actor; "enhanced interrogation" where "torture" is the legally established term. Flag for human; this is judgment-dependent and never auto-fixable.
- **Indie-source rejection re-evaluation.** Pages that cite a tier-1 generalist source for a narrow technical claim where a tier-2 indie source is better. Re-evaluate the source choice using `protocols/source-quality.md` Part 6 rules. Flag for human; the fix is a source swap, not a content edit.
- **Tier-1-out-of-competence detection.** A peer-reviewed paper or an NEJM editorial cited for a claim outside its discipline — for example, a medical-journal editorial cited for a software engineering practice claim. Downgrade the source's effective tier and seek a domain-appropriate source. Flag for human.

## Output format

A lint report is a single markdown file. Sections by severity, in this order:

### Errors (must-fix)

Pages over the 600-line ceiling, root files over 100 KB, contradictions, mis-classified `source-tier` frontmatter, source-laundering chains. The next cohort cannot proceed until these resolve.

```
- `wiki/concepts/pre-infusion.md:## Effects` — contradicts `wiki/concepts/channeling.md:## Causes` on whether pre-infusion reduces channeling. Suggested fix: add a `## Disputed by` section on the loser or split into two pages.
- `wiki/people/jane-doe.md` — declares `source-tier: 1` but cites a press release. Suggested fix: re-run source-quality acceptance gate; correct the tier; flag the affected claims.
```

### Warnings (should-fix)

Orphan pages, missing concept pages (concepts mentioned ≥3 times without a dedicated page), indie-source re-evaluations needed, load-bearing tier-3 claims, pages with no primary sources, out-of-competence citations.

```
- `wiki/techniques/bloom-phase.md` — orphan; no inbound links. Suggested fix: link from `wiki/concepts/pre-infusion.md` or absorb the content there.
- "extraction yield" mentioned 7 times across wiki without a dedicated page. Suggested fix: promote to `wiki/concepts/extraction-yield.md`.
```

### Notes (consider)

Vocabulary drift toward canonical terms (the simple kind, not propaganda framings), stale-but-not-yet-superseded claims, backlink asymmetries already auto-fixed (logged for the audit trail).

```
- `wiki/techniques/grinder-burrs.md:## Background` — uses "conical" where CLAUDE.md vocabulary specifies "conical-burr" as the preferred-spelling. Auto-fixed.
- `wiki/concepts/channeling.md` — cites a 2020 paper; raw/ has no newer source yet, but the field has moved. No action needed; revisit at next ingest.
```

Each finding cites: `file:section`, what's wrong, suggested fix when not obvious. The report is appended to `log.md` with a `## [YYYY-MM-DD HH:MM] lint | <summary>` header.

## Auto-fix vs flag-for-human

Two explicit lists govern what lint may rewrite versus what it must surface for review.

**Auto-fix allowed (lint may rewrite without asking):**

- Missing backlinks. Lint adds the see-also entry on the page that was missing the reciprocal link. The auto-fix is logged at Notes severity so the audit trail captures it.
- Missing newly-canonicalized aliases. When `CLAUDE.md` vocabulary specifies a preferred-spelling and a page uses an unambiguous alias, lint rewrites to the preferred-spelling. Ambiguous cases (alias overlaps with another canonical term) drop to flag-only.

**Flag-only — never auto-fix:**

- Contradictions between pages.
- Vocabulary drift toward propaganda framings.
- Source mis-classification.
- Source-laundering chains.
- Indie-source re-evaluations.
- Out-of-competence citations.
- Load-bearing claims on single tier-3 sources.
- Pages with no primary sources at all.

The asymmetry is deliberate: structural cleanup (backlinks, canonical spelling) has a clear correct answer; epistemic and editorial choices do not. Auto-fixing the latter would erase the human's chance to notice that the wiki had drifted.

## Worked example: a cohort lint run

A grow run has just written a cohort of {{COHORT_SIZE}} pages. Lint fires.

Standard structural checks find: one orphan (`wiki/techniques/bloom-phase.md` has no inbound links), one backlink asymmetry (`pre-infusion.md` links to `channeling.md` but not vice versa), one vocabulary drift (a page uses `conical` where the canonical spelling is `conical-burr`).

Epistemic-hygiene pass finds: one mis-classified tier (`wiki/people/jane-doe.md` declares `source-tier: 1` but cites a press release), one load-bearing tier-3 claim (a popular-press summary used as the sole source for a claim three other pages depend on).

The lint report is structured as:

- Errors: the mis-classified tier (the next cohort cannot proceed until the tier is reconciled).
- Warnings: the orphan, the load-bearing tier-3 claim.
- Notes: the backlink asymmetry (auto-fixed, logged for the audit trail), the vocabulary drift (auto-fixed).

The grow protocol pauses at its post-cohort lint check, surfaces the Errors and Warnings to the user, and waits for direction before starting the next cohort. The two Notes-severity auto-fixes have already landed on disk by the time the user sees the report.
~~~~

## TEMPLATE END

## Notes for future maintainers

The seven epistemic-hygiene checks are what make wyndam wikis distinctive — most wiki tools catch orphans and broken links but not source laundering, propaganda framings, or out-of-competence citations. Removing checks from this list weakens the protocol's main contribution. Adding new checks is fine as long as each new check declares whether it is auto-fixable or flag-only and slots into the appropriate severity bucket in the output format. The auto-fix list should grow only when a check has an unambiguous correct answer; everything judgment-dependent stays flag-only.
