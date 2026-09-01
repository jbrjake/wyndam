## Contents

- When to load this file
- Step-by-step question bank
  - Step 3: Domain capture
  - Step 4: Page-type pack selection
  - Step 5: Source policy
  - Step 6: Source posture
  - Step 7: Scope guardrails
  - Step 8: Voice
  - Step 9: Vocabulary anchors
  - Step 10: Growth posture
  - Optional: frontiers.md
- Confirmation summary
- Refusal recovery

## When to load this file

Load this file from SKILL.md whenever the skill needs precise question phrasing, follow-up prompts, or `AskUserQuestion` option text for any of the ten domain-tuning interview steps. SKILL.md keeps the high-level interview flow lean — the question variants, defaults, and clarifying follow-ups live here so SKILL.md doesn't bloat. Steps 1, 2, 11, 12, and 13 (preflight, target dir confirmation, generation, sanity-render, disengage) are mechanical and don't need question banks; this file covers the eight knowledge-capture steps plus the optional frontiers question.

## Step-by-step question bank

### Step 3: Domain capture

**Question text.**

> What's this wiki for? Give me the domain name (a phrase, not a sentence) and 2-3 sentences about what you intend to track and why.

**Good answer characteristics.**

- Specific, not generic. "Rust async runtime internals" beats "tech." "20th-century US labor movements" beats "history."
- Names artifacts the wiki will track — papers, post-mortems, court rulings, recipes, firsthand observations, transcripts.
- Names the audience — yourself only, your team, an open knowledge base for the public.

**Follow-ups if the answer is too vague.**

- "Say more about what kinds of artifacts you'll be tracking — papers, blog posts, post-mortems, your own observations?"
- "Who's the primary reader — just you, your team, or public?"
- "Is there a comparable existing wiki or notebook you'd point to as inspiration? Even one whose scope you want to differ from is useful."

If after two follow-ups the domain is still mush, surface the problem to the user explicitly: "I can't tune the wiki without a sharper domain. Want to try once more, or abort and come back?"

### Step 4: Page-type pack selection

**Auto-suggest matching logic.**

After capturing the domain answer from step 3, scan the trigger phrases for each pack in [`references/page-type-packs.md`](page-type-packs.md). Apply the tie-breaker rule from that file: count substring/keyword hits per pack; the pack with the most hits wins. On a true tie, surface the ambiguity to the user with `AskUserQuestion` listing the matching packs side-by-side. If no pack matches, fall back to `general-research`. Never silently pick a pack on a tie.

**Customization flow.**

1. Show the user the suggested pack's page-types table verbatim from `page-type-packs.md`.
2. Ask: "Accept as-is, customize, or roll your own?"
3. If "accept as-is" — record the pack name and move on.
4. If "customize" — walk through the page types one at a time. For each, the user can keep, rename, drop, or add a new type. Record every delta as a customization note that flows into the confirmation summary.
5. If "roll your own" — switch to the free-form fallback prompt below.

**Free-form fallback prompt.**

> What page types should this wiki use? List 4-8 type names — examples: technique, person, paper. I'll ask about each one's frontmatter and linking conventions next.

After collecting the names, loop through each: "For `<type>`, what frontmatter fields should every page have? What are its linking conventions to other types?" Stop after the user has defined every type they listed.

### Step 5: Source policy

Eight sub-questions, asked in order. (a)–(e) set what the wiki will trust; (f)–(h) set how it gets hold of anything in the first place, which the interview did not ask about at all until the field review found the gap.

**(a) Acceptable source tiers.** Use `AskUserQuestion` with these options:

- "Tier 1-2 only (strict): cite only primary sources and top-quality secondary. Slower growth, highest trust."
- "Tier 1-3 with tier 3 flagged (default): allow tier 3 sources with an explicit `flag: tier-3` in frontmatter."
- "Tier 1-4 with attribution (permissive): allow tier 4 if attributed and counter-balanced; useful for fast-moving or under-documented domains."
- "Domain-specific custom: I want to define my own tier rules in protocols/source-quality.md."

**(b) Allowlist.** Open-ended.

> Any specific publishers, journals, blogs, or communities you want this wiki to prioritize? (Skip if no preferences — defaults from the page-type pack will be used.)

Free-form. Capture verbatim into the source-quality template's allowlist section.

**(c) Denylist.** Open-ended.

> Any specific outlets you want explicitly excluded? (Skip for defaults — universal refuses from the source-discrimination playbook will be applied either way.)

Free-form. Capture verbatim into the source-quality template's denylist section.

**(d) Verification threshold.** Use `AskUserQuestion` with these options:

- "1 independent source per claim (loose): single tier-1 or tier-2 cite suffices for non-contested claims."
- "2 independent sources for contested claims (default): one source for routine facts, two independent sources whenever a claim is contested or surprising."
- "3 independent sources for any controversial claim (strict): default to two; require three for any claim flagged controversial. Best for adversarial domains like nutrition, security advisories, or political history."

**(e) Epistemic flags.** Open-ended; skippable.

> Any domain-specific epistemic concerns? Examples: "in nutrition, treat industry-funded RCTs with extra scrutiny"; "in security, treat vendor PR as marketing not advisory"; "in history, distinguish primary sources from secondary commentary explicitly."

Free-form. Capture as a list and inject into the source-quality template's epistemic-flags section.

**(f) Retrieval channels.** Open-ended; the answer fills `{{RETRIEVAL_CHANNELS}}` in the ingest template.

> What retrieval channels do you have — open web, browser automation, subscription logins, institutional access — and what rate limits or ToS constraints apply?

Name only channels the user actually has; the acquisition ladder's rungs 7 and 8 reference them by name and are dead prose otherwise. When a login or institutional account is named, capture the rate-limit or ToS constraint alongside it and carry both into the marker — a credential with no stated constraint invites the one kind of blocked source the ladder cannot recover from. This is the single most-repeated human instruction in the field corpus (≥9 times across 6 sessions, some form of "use the browser"), against a skill that mentioned no browser tool anywhere.

**(g) Seed sources.** Open-ended; drives generation step 11.

> Name 1–3 sources this wiki is built outward from — the documents you would hand someone as the starting point.

Capture URL or path per source, verbatim. At least one of these is **fetched to `raw/` before the handoff prints**, so a bare topic name is not an answer here — ask for the locator. If the user genuinely has none, accept that and record it: the wiki starts with an empty `raw/` and grows by pure auto-research, which `protocols/grow.md` supports. What may not happen is what happened in the field, where the pole-star document was named in the project's very first invocation and never fetched at all.

**(h) Supersession.** Open-ended; skippable.

> Does this domain have documents that get superseded or re-issued over time, where a later version might silently inherit a stale framing from an earlier one?

If yes, capture how supersession shows up (revision numbers, dated editions, errata) and append it to the epistemic flags from (e). It is the retraction problem arriving through the front door: a source that is still cited, still resolvable, and no longer current.

### Step 6: Source posture

**Question.**

> What kinds of sources will dominate? This shapes the ingest protocol's emphasis.

**`AskUserQuestion` options (4).**

- "Paper-heavy: research papers, books, formal documents. Ingest emphasizes citation extraction and abstract-vs-body comparison."
- "Web-research-heavy: articles, blog posts, online sources. Ingest emphasizes link-graph analysis and freshness checks."
- "Interview-heavy: transcripts, recordings, primary statements. Ingest emphasizes speaker attribution and quote extraction."
- "Mixed: roughly balanced across the above; ingest applies the appropriate sub-protocol per source."

### Step 7: Scope guardrails

**Open prompt.**

> What's IN scope, and what's OUT? Be specific. Examples by domain: an ML wiki might be IN: "attention mechanisms, transformer variants, training dynamics" and OUT: "computer vision pre-2012, audio synthesis." A history wiki might be IN: "20th-century US labor movements" and OUT: "biographical-only entries; rule-by-rule legal history."

**Encourage explicit OUT statements.** They are the more useful constraint — they keep the wiki from drifting into adjacent territory it can't sustain. If the user gives only IN clauses, prompt: "Anything you want to explicitly rule out? Even one or two OUT clauses helps the lint catch scope creep."

Capture both sets into the schema-template's scope section as bulleted lists.

### Step 8: Voice

**Question.**

> What voice should the wiki write in?

**`AskUserQuestion` options (4) with concrete style samples.**

- **Encyclopedic** — terse, third-person, claim-evidence-citation. Sample: "Attention is a mechanism by which a model weights different parts of its input. First introduced in [[Bahdanau et al. 2014]], it became dominant after [[Vaswani et al. 2017]]."
- **Technical reference** — engineer-talking-to-engineer, code blocks welcome, defensive about edge cases. Sample: "PostgreSQL's MVCC works by giving each transaction a snapshot at start. Important: long-running transactions block VACUUM."
- **Personal notebook** — first-person OK, opinionated, "I think" allowed. Sample: "I find Karpathy's micrograd cleaner than mainstream tutorials because it strips the framework noise."
- **Debate map** — positions tagged, opposing arguments quoted fairly, contested claims marked. Sample: "Position A (Doe 2020): X causes Y. Position B (Smith 2022): X correlates with Y but doesn't cause it; the mechanism is Z."

Record the chosen voice and inject the sample into the generated `CLAUDE.md` as a worked example future contributors can match against.

### Step 9: Vocabulary anchors

**Prompt.**

> Give me 5-10 canonical terms this wiki should standardize. For each: the preferred spelling, common aliases to rewrite, and a one-line definition. The page-type pack ({{PAGE_TYPE_PACK}}) suggested some terms — accept those, edit, or replace.

**Examples by domain.**

- ml-research: "attention" — preferred over "self-attention" when context is clear; "transformer" — aliases: "txfm", "xfmr"; "RLHF" — preferred over "reinforcement learning from human feedback" after first definition.
- security: "CVE" — preferred over "vulnerability ID"; "threat model" — distinct from "attack surface"; "RCE" — preferred over "remote code execution" in titles, spelled out on first body use.
- history: "the Great Migration" — distinguish from "the Migration Period (Europe)"; "Reconstruction" — capitalized when referring to the US 1865-1877 period.

**Capture format.** A markdown table with the schema's columns, in the schema's order: `term | definition | preferred-spelling | aliases-to-rewrite`. It lands in the generated `CLAUDE.md` as `{{VOCAB_TABLE}}` and is the baseline `protocols/lint.md` holds pages against. Seed 5–10 rows and stop there: after bootstrap a term earns a row at ≥3 pages, and lint fires a consolidation trigger at 20 rows.

### Step 10: Growth posture

**Question.**

> How autonomous should the wiki be when growing?

**`AskUserQuestion` options (3) with trade-off explanations.**

- **Pause per ingest (Karpathy's default).** The wiki confirms with you before each page write. Trade-off: high-quality, slow. Best when you're still learning the domain or want every page to feel hand-curated.
- **Batch of N (default N=5).** The wiki proceeds autonomously through cohorts of 5 pages, then surfaces a batch summary for review. Trade-off: balanced; matches most users. Best for steady-state growth once the page-type conventions feel right.
- **Autonomous.** The wiki writes without confirmation. Trade-off: fastest; best when you've worked with the wiki long enough to trust its judgment, or when bulk-importing a large existing corpus.

**State this when presenting the third option, in these words:** *"Autonomous removes the confirmation prompts. It does not remove the structural checks — size ceilings, raw-provenance, orphans and dangling links always run."* The earlier phrasing of this option promised that "lint catches issues retroactively", and lint did not: across the four lowest-supervision field sessions — two human turns each, 128–213 tool calls — the output shape was identical every time. Raw files in, edits appended to one already-oversized page, **zero new pages and zero splits**. Every structural repair in the whole corpus was owner-initiated.

If the user picks "Batch of N", offer to override the default 5: "Want a different cohort size? (Type a number, or accept default 5.)"

**The stored posture is binding.** A terse continuation — "keep going", "keep processing" — is not an upgrade to `autonomous`. Whatever `CLAUDE.md` records is what governs, however the continuation is phrased; a posture that can be raised by a two-word message is not a posture.

### Optional: frontiers.md

**Question.**

> Should the wiki maintain a `frontiers.md` queue of next-topics surfaced during research? (Opt-in.)

**`AskUserQuestion` options (2).**

- "Yes (queue suggestions in frontiers.md)."
- "No (suggestions appear in the log period only)."

The answer governs the grow protocol's queueing, not the file: `frontiers.md` is created at bootstrap either way, because `protocols/ingest.md` records `BLOCKED` sources in it and `protocols/evidence.md` queues `NEEDS-ARTIFACT` there no matter what was answered here. A "no" means grow leaves next-topics in the log period instead; the file still exists, holding the evidence-path entries alone.

## Confirmation summary

At the end of the interview, before generation, the skill recaps every answer to the user for final approval. Render the following markdown template, substituting the captured values inline:

```markdown
## Wiki bootstrap summary

- **Domain:** <step 3>
- **Page-type pack:** <step 4 — pack name + customizations>
- **Source policy:** tier <step 5a>, verification <step 5d>, allow=<5b>, deny=<5c>, flags=<5e>
- **Retrieval channels:** <5f — channels, with any rate-limit or ToS constraint>
- **Seed sources:** <5g — the 1–3 locators, or "none named">
- **Supersession:** <5h, or "not applicable">
- **Source posture:** <step 6>
- **Scope:** in=<step 7 in>, out=<step 7 out>
- **Voice:** <step 8>
- **Vocabulary:** <step 9 terms count>
- **Growth posture:** <step 10>
- **Frontiers file:** <yes/no>
- **Target dir:** <step 2>

Confirm? (yes / edit step N / abort)
```

If the user replies "edit step N", re-run that step's question bank section in isolation, update the captured value, then re-render the summary. If "abort", route to refusal recovery's abort path. Only "yes" triggers generation (Task 12).

## Refusal recovery

What to do if the user refuses to answer a step.

- **Skip with default (note in log).** Steps 5b (allowlist), 5c (denylist), 5e (epistemic flags), 5g (seed sources — the default is an empty `raw/`, stated plainly at handoff), 5h (supersession), 9 (vocabulary anchors), and the optional frontiers question all have sensible defaults. Apply the default, record `step <N>: skipped, default applied` in the wiki's current log period (`log/YYYY-MM.md`) under the bootstrap entry, and continue.
- **Defer (revisit at end).** The user wants to skip and come back. Mark the step as `PENDING` in the running answer set, continue to the next step, and re-prompt for any PENDING steps after step 10 but before the confirmation summary. If still PENDING after the second pass, treat as an explicit skip-with-default for the optional steps and as a re-prompt-with-clarification for required steps.
- **Abort with no writes.** The user wants to stop entirely. Exit cleanly without touching the target directory: do not create files, do not modify existing files, do not write a partial log. Print a one-line confirmation: "Aborted. No files were written to <target dir>."
- **Required fields cannot be skipped.** Step 3 (domain), step 7 (scope), and step 8 (voice) are required — the rest of the generation pipeline cannot produce coherent output without them. If the user tries to skip any of these, re-prompt with an explanation: "I need this to generate the wiki. <one-line reason>. Want to answer, defer, or abort?" Loop until you get a value, a defer, or an abort.
