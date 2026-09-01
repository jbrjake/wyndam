# Grow protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md interview step 11 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/grow.md` and becomes the workflow the wiki executes whenever the user asks to grow the wiki from a topic phrase rather than from a pre-supplied source. Grow is the protocol that lets the wiki bootstrap pages with no or few seed inputs, in contrast to `protocols/ingest.md` which assumes a source is already in hand. The master schema for the host wiki lives in [`references/schema-template.md`](schema-template.md); this file slots underneath it as one of the operational protocols referenced by the Operating protocols table in `<wiki>/CLAUDE.md`.

## Substitution markers

The skill must replace every `{{...}}` marker below with the corresponding interview answer before writing the output. Only the four markers in this table appear in the template; renaming any of them silently will break the cross-check diff in Task 8's validation step.

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used here in the protocol's title line. | 3 |
| `{{COHORT_SIZE}}` | Pages per cohort before lint runs. Default 5; lifted from growth posture. | 10 |
| `{{GROWTH_POSTURE}}` | One of `pause-per-ingest`, `batch-of-N`, or `autonomous`. Drives confirmation behavior at steps 1 and 4. | 10 |
| `{{FRONTIERS_FILE_OPTIONAL}}` | `true` or `false`. Opt-in to maintain a `frontiers.md` queue of next-topics surfaced during research. | 9 |

## TEMPLATE START

~~~~markdown
# Grow protocol — {{DOMAIN_NAME}}

## Contents

- [When this protocol applies](#when-this-protocol-applies)
- [Active configuration](#active-configuration)
- [Mode selection](#mode-selection)
- [The 8-step grow workflow](#the-8-step-grow-workflow)
- [Vocabulary derivation for step 3 queries](#vocabulary-derivation-for-step-3-queries)
- [Delegated research](#delegated-research)
- [Safety rails](#safety-rails)
- [Failure handling](#failure-handling)
- [Worked example: pure auto-research run](#worked-example-pure-auto-research-run)

## When this protocol applies

Trigger phrases:

- "grow X" or "grow the wiki on X"
- "research X for the wiki"
- "build out X"
- topic-given-with-empty-raw (the user names a topic and `raw/` is empty)

If the user passes a source instead of a topic phrase, route to `protocols/ingest.md` rather than this protocol.

## Active configuration

**Growth posture for this wiki:** `{{GROWTH_POSTURE}}`

The conditional behaviors below reference this value. When step 1 says "Confirm with user UNLESS growth-posture is autonomous", check against the value above. The same applies to step 4's cohort-plan confirmation. **One thing this value never governs:** a negative or closing claim — "no evidence that X", "this pathway is retired", "the topic is adequately covered" — halts for human confirmation in every posture, `autonomous` included, and ships only with a `## Search declared` block naming what was *not* searched and would change the answer. Until both hold the state stays `OPEN`, never `RETIRED` or `RULED OUT` (`protocols/evidence.md` P6).

**The value above is the only posture there is.** It is read from `CLAUDE.md`, not inferred from how the user phrased their last message. "Keep going", "keep processing", "carry on" continue the run *at the configured posture*; none of them is an upgrade to `autonomous`. And whatever the posture, the four posture-independent checks in `protocols/lint.md` — size ceilings, raw-provenance, orphans, dangling links — still run after every cohort. Autonomous removes the confirmation prompts; it does not remove the structural checks.

## Mode selection

Pick one of three modes before starting step 1. The mode chosen drives step 3's source-acquisition sub-flow.

- **Pure auto-research:** `raw/` is empty AND no seed sources passed at invocation. The grow protocol must build the source set from scratch via WebSearch. Highest source-quality-gate exercise; expect 30-60% rejection rates on first-pass results.
- **Anchored:** the user passed 1-3 seed URLs/files at invocation. The seed sources anchor the topic frame; auto-research fills the gaps the seeds raise but do not answer. Lower rejection rates because the seeds usually point at sane neighbors.
- **Augment-only:** the user said "expand on existing X" AND `wiki/X.md` already exists. No new top-level topic page; the protocol extends the existing one and writes adjacent satellite pages. Scope is bounded by the existing page's open questions and the latest lint output.

The selected mode is recorded in the current log period at step 1 so the audit trail shows which sub-flow ran. If two modes would both apply (e.g. seed sources passed AND existing page exists), prefer augment-only and treat the seeds as additional inputs to the existing page rather than starting a new one.

## The 8-step grow workflow

1. **Frame the topic.** Restate the topic phrase in the wiki's voice. Identify the page-type from `protocols/page-types.md` that the topic maps to (concept, person, paper, technique, event, etc.). Confirm both the framing and the page-type with the user UNLESS growth-posture is `autonomous`.
2. **Survey what's already known.** Grep `index.md` for the topic and obvious aliases. If existing pages exist, branch into the augment-only sub-flow and skip ahead to step 3's augment-only branch.
3. **Source acquisition.** Three sub-modes per the mode selection above:
   - **Pure auto-research:** WebSearch with N=5 queries derived from the canonical vocabulary in `CLAUDE.md`. Filter every result through the `protocols/source-quality.md` acceptance gate before fetching any URL. For each accepted source, **fetch the bytes** to `raw/<slug>.<ext>` as fetched — the slug under the filename cap in `protocols/ingest.md`, with the source's long title in its sidecar — working the acquisition ladder there when the first fetch fails — a search-result snippet is not a source. Commentary you write about it goes to `notes/<slug>.md`, never to `raw/`. Two records, two places — never one file doing both:
     - **Custody** → `raw/<slug>.<ext>.prov.yml`, the sidecar spec in `protocols/ingest.md`. No sidecar, no citation.
     - **Acceptance verdict** → frontmatter on `notes/<slug>.md`: `source-type`, `source-tier`, `query-used`, `quality-flags`, `accepted-with-flag-reason`.
   - **Anchored:** Read the seed sources first. Identify natural follow-up queries the seeds raise but do not answer. Then run auto-research to fill those gaps. Each follow-up source still passes the acceptance gate before saving.
   - **Augment-only:** Re-read the existing wiki page. Identify the gaps the page itself flags (e.g. `## Open questions`) or that the most recent lint surfaced. Search to fill exactly those gaps; do not expand scope opportunistically.
4. **Cohort plan.** Before writing any wiki pages, draft a one-page plan: pages to write, dependency order (which pages must exist before others can link to them), and which sources feed each page. Show the plan to the user for pruning UNLESS growth-posture is `autonomous`. The plan is saved as a comment block at the top of the next log entry so the audit trail captures what was attempted, not just what landed.
5. **Write pages one at a time.** For each page in cohort order:
   - Read all relevant raw sources end-to-end.
   - Write `wiki/<category>/<slug>.md` with the required frontmatter from `protocols/page-types.md`.
   - Canonical vocabulary from `CLAUDE.md` for the wiki's own prose; **quote load-bearing claims verbatim** — character-exact, attributed, with a locus (`p.12`, `§Results ¶3`). Cleaned up is not a quote. Paraphrase only as labeled commentary in `## Wiki framing`, never as source content.
   - Insert `[[wikilinks]]` to existing pages — verify with grep first that the target page actually exists. Do not link to pages that have not been written yet; queue those links for the next cohort.
   - **Say which links carry weight.** A claim taken from another page rather than from an artifact is written `via [[Page]]`; without the mark it reads as navigation and the inheritance is lost. Several artifacts on one claim are joint support unless the line says `or` between them. Both cost a word at write time and cannot be recovered afterwards — a later reader cannot tell what a page inherited, and neither can a retraction.
   - Cross-add backlinks: every page linked-to gets a reciprocal `[[<new-page>]]` in its see-also section.
   - Update `index.md` with the new entry and one-line summary.
   - Append to the current log period (`log/YYYY-MM.md`): `## [YYYY-MM-DD HH:MM] grow | <title> | <one-line summary>`.
6. **Lint after each cohort.** Default cohort size is {{COHORT_SIZE}} pages. Once the cohort is written, invoke `protocols/lint.md`. Fix orphans, contradictions, and vocabulary drift before starting the next cohort. Lint failures block the next cohort from starting. **Never invoke `protocols/truth-audit.md` from here** — an audit run by the context that wrote the pages is not an audit. Carry its `STALE-VERIFICATION` warnings into `STATE.md` for a later session instead.
7. **Stop conditions.** Halt when ANY of the following hits:
   - Cohort plan exhausted (every page in the plan has been written and linted).
   - User halts (explicit "stop" or comparable).
   - **The cohort plan contains no new page** — only edits to existing pages. Stop and ask whether a split is the actual work. A cohort that adds bytes to pages that already exist is accretion, and it is what every low-supervision session in the field produced: raw in, one page longer, zero new pages, zero splits.
   - Three consecutive WebSearches return only sources already cited in `raw/` — **the query set is exhausted**. That is a fact about the search, not about the topic; writing it up as "adequately covered" is a negative claim and takes the route in [Active configuration](#active-configuration).
8. **Hand back.** Print a closing summary: pages added (with paths), log entries written, and a list of suggested next topics surfaced during research. If `{{FRONTIERS_FILE_OPTIONAL}}` is `true`, queue the suggested next topics in `frontiers.md` rather than only printing them.

## Vocabulary derivation for step 3 queries

The five WebSearch queries at step 3 (pure-auto-research sub-mode) are not free-form. They derive from the canonical vocabulary table in `<wiki>/CLAUDE.md` per these rules:

- One query is the bare topic phrase.
- Two queries pair the topic with a top-level adjacent concept from `CLAUDE.md` (e.g. for an espresso wiki, the adjacent concept might be "channeling" or "extraction yield").
- One query pairs the topic with a known controversy or open question, drawn from any existing `## Disputed by` sections in adjacent pages.
- One query pairs the topic with a methodological qualifier (e.g. "study", "review", "meta-analysis") to bias toward higher-tier sources.

If `CLAUDE.md` has fewer than three vocabulary entries to draw from, fall back to topic-phrase variants and surface a note to the user that the vocabulary corpus is thin. Do not pad the query set with model-generated synonyms not grounded in `CLAUDE.md`.

## Delegated research

A background agent — a subagent, a research tool, anything that runs its own searches and hands back prose — is a search that happened in a context this one will never see again. Three rules keep it from evaporating.

**Persist the report verbatim before synthesizing from it.** It lands at `notes/research/<YYYY-MM-DD>-<slug>.md`, with frontmatter naming what produced it, when, the prompt it was given, and the queries it ran. Write the file first and read it for content second: a report folded into a cohort plan and then dropped takes its own searches with it, and no later session can tell that the ground was already covered.

**Copy its negative-search section, and treat a report without one as incomplete.** What an agent checked and found empty is the most expensive knowledge in the run to regenerate, and it is the only part that leaves no other trace — every positive finding leaves an artifact in `raw/`, the negatives leave nothing at all. Ask for the missing section, or record in the report's frontmatter that none was given, which is itself worth knowing. This is also where Precondition 6's `## Search declared` block comes from: a negative claim needs a declared search naming what was *not* searched, and that text is the report's rather than a later reconstruction of it.

**The report is a map, not evidence.** It is model-authored, so it lives under `notes/` and may never appear in a `sources:` field. Every claim in it that reaches `wiki/` is re-grounded on an artifact this run actually fetched into `raw/`, with its own sidecar and its own character-exact quote. An agent's confident prose about a document it read is the exact shape of the field's central defect; the only thing that makes it safe is that it is filed where prose goes.

## Safety rails

- Every claim in a generated wiki page must trace to a `[[raw/...]]` artifact — and `raw/` holds only bytes fetched from outside the model, never your own prose about them. No memory-only facts. If the model wants to assert something it cannot ground in `raw/`, it must either obtain a source or omit the claim. This is the single rule that separates a wiki from a hallucination cache.
- The fetched artifact is saved to `raw/` so the wiki stays reproducible and citable from the human side later. The artifact is the receipt; deleting it deletes the citation. A `raw/*.md` with no non-`.md` sibling is ungrounded, and lint errors on it.
- Lint runs frequently (after every cohort, not just at session end) so vocabulary and quality drift get caught while the session is hot and the model still has the source material in context. Drift caught after the session ends is harder to fix because the source context is gone.

## Failure handling

- **WebSearch unavailable.** Fall back to anchored or augment-only mode. Never fabricate sources to keep the workflow moving. If neither fallback applies (no seed sources, no existing page), halt with a clear error.
- **Source accepted but not obtainable.** Work the acquisition ladder in `protocols/ingest.md`. If it is exhausted, record `BLOCKED: <source> — <rungs tried>` and drop the claim the source would have supported. Never substitute an adjacent source, never lower the tier, never ship the page with the gap flagged for later. This is the one failure the protocol used to license, and it is the one that cost the most.
- **Acceptance gate rejects all top results.** Escalate to the user with: "the literature on this topic seems thin or low-quality; want to refine the topic or accept lower-tier sources for this batch?" Do not silently lower the bar.
- **Cohort plan rejected by user.** Halt the run. Do not write any pages from that cohort. The rejection is logged so a future session can see what was tried and why it stopped.
- **Frontiers queueing requested and `frontiers.md` is missing.** Append to it; bootstrap creates it whatever the user answered about queueing, because the evidence protocols record `BLOCKED` and `NEEDS-ARTIFACT` there regardless. If it is gone, recreate it with the header `# Frontiers — {{DOMAIN_NAME}}` and report the gap rather than absorbing it: lint reports the same absence.
- **Lint blocks the next cohort.** Stop, surface the lint failures to the user, and offer two options: (a) fix the cited drift before continuing, or (b) shrink the next cohort to one page so the model spends more attention per page. Do not skip lint to keep momentum.
- **Wikilink target missing at write time.** If step 5 wants to link `[[X]]` but `wiki/.../X.md` does not exist, demote the link to plain text and queue the missing page in `frontiers.md` (or in the in-session cohort plan if `{{FRONTIERS_FILE_OPTIONAL}}` is `false`). Never write a dangling wikilink expecting future cleanup.

## Worked example: pure auto-research run

User invokes: `grow the wiki on pre-infusion`. `raw/` is empty. Mode resolves to **pure auto-research**.

Step 1 (frame): "Pre-infusion is the controlled wetting phase before the main extraction pressure ramps. Page-type: technique." User confirms.

Step 2 (survey): grep `index.md` for `pre-infusion` returns no hits. No augment branch.

Step 3 (source acquisition): WebSearch fires five queries derived from `CLAUDE.md` vocabulary — "pre-infusion espresso channeling", "pre-infusion pressure profile", "pre-infusion dark roast", "pre-infusion light roast", "pre-infusion bloom phase". Twelve results return. The acceptance gate accepts seven (three peer-reviewed papers, two vendor whitepapers flagged for vendor bias, two practitioner posts), rejects five (one paywall, four blog posts with no methods section). Each accepted source is fetched to `raw/<slug>.pdf` or `.html` with its sidecar; the reading notes go to `notes/<slug>.md`.

Step 4 (cohort plan): plan lists four pages — `pre-infusion.md` (parent), `pre-infusion-by-roast.md`, `channeling.md`, `bloom-phase.md` — with `pre-infusion.md` first so the rest can backlink. User prunes `bloom-phase.md` ("not yet, do that next session"). Plan now three pages.

Step 5 (write): three pages drafted in dependency order. Each page reads its assigned raw sources, uses canonical vocabulary, inserts wikilinks only to pages already on disk, and adds reciprocal backlinks. `index.md` and the current log period updated after each page.

Step 6 (lint): cohort size {{COHORT_SIZE}} hit. Lint runs. One orphan flagged (a wikilink to `[[basket-types]]` that doesn't exist yet) — converted to a plain-text mention with a `frontiers.md` queue entry.

Step 7 (stop): cohort plan exhausted. Halt.

Step 8 (hand back): summary printed — three pages added, three log entries, two suggested next topics (`bloom-phase`, `basket-types`) queued in `frontiers.md` since `{{FRONTIERS_FILE_OPTIONAL}}` is `true` for this wiki.
~~~~

## TEMPLATE END

## Notes for future maintainers

The 8-step count mirrors `protocol-ingest.md` deliberately so the lint protocol (Task 9) can treat ingest and grow as parallel artifact-producers: each grow page is functionally an ingest with a model-generated source-set rather than a user-supplied one. Step 3 is where the source-quality acceptance gate gets exercised hardest; if the rules in `protocols/source-quality.md` change, the raw-frontmatter spec embedded in step 3 may also need updating to keep the captured fields aligned with the gate's outputs.

The `frontiers.md` opt-in (interview step 9 add-on) is deliberately optional rather than default-on. Wikis where the user wants tight curation tend to find a frontiers queue noisy; wikis aiming at breadth tend to find it indispensable. The marker `{{FRONTIERS_FILE_OPTIONAL}}` lets the same template serve both postures without forking the protocol.
