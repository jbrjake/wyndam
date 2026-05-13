# Wyndam — Knowledge Wiki Forge Skill — Design

**Date:** 2026-05-13
**Status:** Approved design, ready for implementation planning
**Plugin:** wyndam (already scaffolded at `/Users/jonr/Documents/non-nitro-repos/wyndam/`)
**Skill name:** `forging-knowledge-wiki`

## 1. Purpose

Wyndam is a one-shot **forge** for Karpathy-style LLM knowledge wikis. Invoking the skill conducts a domain-tuning interview, then writes a fully self-sufficient wiki tree at a path the user picks. The generated wiki carries its own progressively-disclosed `CLAUDE.md` schema and `protocols/` directory, so after bootstrap the wyndam plugin is no longer required — the wiki maintains itself when re-opened in Claude Code.

The wiki must be capable of growing without seed documents: given a topic phrase, it can do its own web research and produce a coherent, internally-cross-referenced cluster of pages — same conventions as a hand-curated ingest. It must also exercise serious source discrimination, including correctly elevating obscure-but-authoritative indie sources (the obsessive expert blog, the kernel mailing list post, the moderated-subreddit answer) while rejecting AI slop, SEO chum, and bad-faith content.

## 2. Scope boundaries

- **In scope:** scaffolding the wiki, generating the bespoke `CLAUDE.md` schema, generating all protocol files, initializing empty content directories with growth-ready structure. The skill exits after bootstrap.
- **Out of scope:** ongoing ingest/lint/query (handled by the generated wiki's own CLAUDE.md). No long-running maintenance skills inside wyndam. No per-domain catalog of sub-skills.
- **Tooling assumption:** Obsidian-native (`[[wikilinks]]`, YAML frontmatter, Dataview-friendly).

## 3. Architecture

### 3.1 Wyndam plugin layout (the forge)

```
wyndam/
├── .claude-plugin/plugin.json          (existing, points to ./skills/)
└── skills/
    └── forging-knowledge-wiki/
        ├── SKILL.md                    (~300-450 lines: interview + scaffold orchestrator)
        └── references/                 (one level deep, per current best practices)
            ├── domain-tuning-interview.md
            ├── page-type-packs.md      (catalogs: ML, legal, medical, history, philosophy, security, etc.)
            ├── schema-template.md      (master template for generated <wiki>/CLAUDE.md)
            ├── protocol-ingest.md      (template for <wiki>/protocols/ingest.md)
            ├── protocol-grow.md        (template for the seed-from-research workflow)
            ├── protocol-lint.md
            ├── protocol-query.md
            ├── protocol-page-types.md
            ├── protocol-source-quality.md (template; populated from source-discrimination.md + interview)
            ├── source-discrimination.md (master playbook — see §7)
            ├── obsidian-conventions.md (wikilinks, frontmatter, Dataview)
            └── seed-research-techniques.md
```

No `scripts/`. The skill runs entirely as instructions, using Claude's native tools (Read, Write, WebSearch, Glob, Grep).

### 3.2 Generated wiki layout (the artifact)

```
<wiki-root>/
├── CLAUDE.md                  (schema — concise overview + pointers to protocols/)
├── README.md                  (human-facing intro)
├── index.md                   (page catalog with one-line summaries)
├── log.md                     (append-only chronological record)
├── raw/                       (source documents)
│   └── .gitkeep
├── wiki/                      (LLM-authored pages)
│   └── .gitkeep
└── protocols/
    ├── ingest.md              (workflow when new raw source arrives)
    ├── grow.md                (auto-research workflow when raw is empty/sparse)
    ├── lint.md                (periodic health check)
    ├── query.md               (how to answer a user question against the wiki)
    ├── page-types.md          (domain-specific page taxonomies + frontmatter schemas)
    └── source-quality.md      (domain-tuned source policy + acceptance checklist)
```

### 3.3 Frontmatter for the skill

```yaml
---
name: forging-knowledge-wiki
description: Scaffolds a new Karpathy-style LLM knowledge wiki for a chosen domain. Conducts a domain-tuning interview, then writes a self-sufficient wiki tree (CLAUDE.md schema, protocols/, raw/, wiki/, index.md, log.md) that the user maintains afterward. Use when the user wants to start a new knowledge base, build a personal wiki, set up an LLM-maintained knowledge wiki, or create a domain-specific reference repo. Triggers on phrases like "new wiki", "knowledge base", "second brain", "set up a wiki for X", "Karpathy wiki".
argument-hint: [topic-or-path]
allowed-tools: Read Write Glob Grep Bash WebSearch
---
```

`disable-model-invocation` is intentionally NOT set (default `false` applies) so the skill can auto-load when the description matches the user's request. The interview itself confirms intent before any writes occur, so accidental triggering can't damage anything — at worst the user says "no" and the skill exits.

## 4. Invocation flow (the interview)

1. **Preflight.** Parse `$ARGUMENTS`. If a path: target dir. If a phrase: candidate domain. If empty: ask both.
2. **Confirm target dir.** Default to `./<slug>`. If `<dir>/CLAUDE.md` exists, refuse and require explicit confirmation.
3. **Domain capture.** One question: domain name + 2-3 sentences of intent.
4. **Page-type pack.** Skill loads `references/page-type-packs.md` (progressive disclosure — only now), suggests a starter pack, lets user accept/customize/free-form.
5. **Source policy.** Skill loads `references/source-discrimination.md`, surfaces the source-type catalog relevant to the chosen domain, asks user about (a) acceptable source tiers (default ≤2 with tier 3 flagged), (b) explicit allowlist (preferred publishers/journals/blogs/communities), (c) explicit denylist, (d) verification threshold for contested claims, (e) any domain-specific epistemic flags (e.g. "in nutrition, treat industry-funded RCTs with extra scrutiny").
6. **Source posture.** One question: paper-heavy / web-research-heavy / interview-heavy / mixed. Determines emphasis in `protocols/ingest.md`.
7. **Scope guardrails.** One open prompt: what's IN, what's OUT. Stored verbatim in CLAUDE.md.
8. **Voice.** One question: encyclopedic / technical-reference / personal-notebook / debate-map. Picks tone defaults.
9. **Vocabulary anchors.** Ask for 5-10 canonical terms the wiki should standardize. Optional — skill suggests from the page-type pack if user passes.
10. **Growth posture.** One question: pause-per-ingest / batch-of-N / autonomous.
11. **Generate.** Skill loads `references/schema-template.md` + every `references/protocol-*.md` it needs, instantiates them with the answers, writes the wiki tree.
12. **Sanity-render.** Print a tree of what was written and a "what to do next" paragraph.
13. **Disengage.**

Mechanical:
- Each interview step uses `AskUserQuestion`.
- Reference files load only when needed.
- All answers accumulate in a working "answers" block carried through the conversation; step 11 does template substitution.

## 5. Generated wiki schema (`<wiki>/CLAUDE.md`)

Top-level CLAUDE.md is concise (~150-200 lines). Sections, in order:

- **What this is** — verbatim from interview step 3.
- **Scope** — IN / OUT from step 7.
- **Voice** — paragraph from step 8.
- **Canonical vocabulary** — table from step 9: term | definition | preferred-spelling | aliases-to-rewrite.
- **Source policy** — summary of step 5 answers; pointer to `protocols/source-quality.md`.
- **Epistemic philosophy** — single paragraph: *"This wiki prioritizes evidence of expertise over credentials of expertise. A self-published obsessive who has demonstrably worked the problem outranks a generalist tier-1 outlet writing outside its competence. The citation graph and the texture of the writing are the dominant signals, not the masthead."*
- **Directory contract** — what each top-level dir holds.
- **Page-type taxonomy** — table from step 4: type | purpose | required frontmatter | linking conventions.
- **Operating protocols** — pointer table:
  - New raw source → `protocols/ingest.md`
  - User question → `protocols/query.md`
  - Grow with no/few sources → `protocols/grow.md`
  - Periodic health check → `protocols/lint.md`
  - Source acceptance check → `protocols/source-quality.md`
  - Page-type rules → `protocols/page-types.md`
- **Linking conventions** — `[[wikilinks]]` between wiki pages, `[[raw/<filename>]]` for source citations, every linker responsible for backlinks.
- **Growth posture** — verbatim from step 10.
- **Append on every operation** — log.md format spec: `## [YYYY-MM-DD HH:MM] <op> | <title> | <one-line summary>`.

Schema reads like a hand-written codex, not a generated artifact. Closes with a single line: `<!-- Generated by wyndam on YYYY-MM-DD; edit freely. -->`

Each `<wiki>/protocols/*.md` is ~100-200 lines with TOC at top. Loaded on-demand by the wiki's CLAUDE.md.

### 5.1 protocols/ingest.md (template, customized per domain)

1. Run source-acceptance checklist from `protocols/source-quality.md`. If REJECT, stop, log rejection, do not save to `raw/`.
2. Read source completely.
3. Identify which existing wiki pages this affects (grep `index.md` for related concepts).
4. Discuss key takeaways with user (skip if growth-posture=autonomous).
5. Write/update summary page in `wiki/<category>/`.
6. Update `index.md`.
7. Update affected concept pages — add backlinks.
8. Append to `log.md`.

### 5.2 protocols/lint.md (template, customized per domain)

Find:
- Contradictions between pages.
- Stale claims superseded by newer sources.
- Orphan pages with no inbound links.
- Concepts mentioned ≥3 times across wiki without dedicated page.
- Backlink asymmetries (A links to B but B doesn't acknowledge A).
- Vocabulary drift away from canonical terms.
- **Epistemic-hygiene pass:** load-bearing claims resting on a single tier-3 source; pages with no primary sources at all; mis-classified `source-tier` frontmatter values; suspected source-laundering chains; vocabulary drift toward known propaganda framings; pages where an indie source was rejected when it was actually the deepest extant source on the topic — re-evaluate; pages where a tier-1 source is being cited for a claim outside its competence — downgrade and seek a domain-appropriate source.

### 5.3 protocols/page-types.md

Domain-specific. For an ML wiki: paper pages must have frontmatter `arxiv-id`, `authors`, `year`, `tldr`. Concept pages must have `aliases` and `see-also`. People pages must have `affiliations` and `key-contributions`. The page-type-pack chosen at step 4 supplies the catalog; the skill writes it into this file with full frontmatter schemas.

### 5.4 Page frontmatter standard (universal)

Every wiki page carries at least:
```yaml
---
title:
type:                  # from page-type taxonomy
created:
updated:
sources:               # list of [[raw/...]] references
source-tier:           # min tier among sources backing load-bearing claims
evidence-quality:      # strong | mixed | weak | contested
single-source: false   # true triggers lint flag
aliases:               # for vocabulary normalization
see-also:              # cross-refs as wikilinks
---
```

Dataview can then surface low-confidence pages, single-source pages, etc.

## 6. Growth protocol (`<wiki>/protocols/grow.md`)

Triggered when wiki's CLAUDE.md routes for "grow X", "research X for the wiki", "build out X", or topic-given-with-empty-raw.

1. **Frame the topic.** Restate. Identify page-type from `protocols/page-types.md`. Confirm with user unless growth-posture=autonomous.
2. **Survey what's already known.** Grep `index.md`. If existing pages exist, branch into expansion sub-flow.
3. **Source acquisition.** Mode is selected by the wiki's CLAUDE.md based on what the user provided: empty `raw/` and no seed sources → **pure auto-research**; user passed 1-3 seed URLs/files → **anchored**; user said "expand on existing X" → **augment-only**.
   - **Pure auto-research:** WebSearch with N=5 queries derived from canonical vocabulary. Filter results through `protocols/source-quality.md` acceptance gate before saving any URL. Save accepted sources as `raw/<slug>--<source-id>.md` with frontmatter `{source-type, source-tier, retrieved, url, query-used, provenance-notes, quality-flags, accepted-with-flag-reason}`.
   - **Anchored:** Read the seed sources, identify natural follow-up queries, then auto-research to fill gaps. Each follow-up source still passes the acceptance gate.
   - **Augment-only:** Re-read existing wiki page, identify gaps the page itself flags or that lint surfaced, search to fill those.
4. **Cohort plan.** Before writing any wiki pages, draft a one-page plan: pages to write, dependency order, sources feeding each. Show to user for pruning (skip if autonomous).
5. **Write pages one at a time.** For each:
   - Read all relevant raw sources.
   - Write `wiki/<category>/<slug>.md` with required frontmatter.
   - Use canonical vocabulary; rewrite source language into the wiki's voice.
   - Insert `[[wikilinks]]` to existing pages (verify with grep first).
   - Cross-add backlinks to linked-to pages.
   - Update `index.md`.
   - Append to `log.md`.
6. **Lint after each cohort** (default 5 pages). Fix orphans, contradictions, vocabulary drift while the session is hot.
7. **Stop conditions.** Cohort plan exhausted, user halts, or three consecutive WebSearches return only sources already cited.
8. **Hand back.** Print: pages added, log entries, suggested next topics surfaced (queue in `frontiers.md` if the wiki uses one — picked during interview as optional).

Safety rails baked in:
- Every claim in a generated wiki page must trace to a `[[raw/...]]` source. No memory-only facts.
- WebSearch results saved to `raw/` so the wiki remains reproducible and citable from the human side later.
- Lint runs frequently so vocabulary and quality drift get caught while the session is hot.

## 7. Source discrimination (`references/source-discrimination.md` + `<wiki>/protocols/source-quality.md`)

The master playbook is `references/source-discrimination.md` in wyndam (~400-600 lines, with TOC). It is loaded during interview step 5 and then again to populate the per-wiki `protocols/source-quality.md` (the domain-tuned subset).

### 7.1 Tiering model (the key shift)

Tier is not assigned by source-type alone:

```
final_tier = source_type_baseline
           + expertise_tell_adjustments
           + citation_graph_adjustments
           − bad_faith_deductions
           − slop_signal_deductions
```

A peer-reviewed paper starts at tier 1 but can drop to 4 (predatory journal, retracted, gift-authorship). A random blog post starts at 4 but can rise to 1 if author has demonstrated expertise + content shows depth + cited by canonical sources.

### 7.2 Part 1 — Universal framework

Primary / secondary / tertiary distinction. Wiki pages are *tertiary* and must cite primary or secondary; never tertiary-citing-tertiary. Tier model 1-5 (1=primary/authoritative; 2=high-quality secondary; 3=use-with-attribution; 4=cite-only-as-evidence-of-itself; 5=refuse). Provenance criteria: identifiable author, verifiable credentials, institutional affiliation, conflicts disclosed, corrections policy, retraction history, citation graph.

### 7.3 Part 2 — Source-type catalogs

Synthesizing consensus from Wikipedia RSP, Ad Fontes, AllSides, NewsGuard, Cochrane — never picking a single arbiter:
- **Academic/scientific:** peer-reviewed journals (with predatory-journal heuristics), preprints flagged as "not peer-reviewed", conference proceedings ranked by venue, retraction-watch awareness, replication-crisis flags for soft-science fields.
- **News:** wire (AP/Reuters/AFP/Bloomberg-news) → major newspapers w/ corrections policy (NYT/WaPo/WSJ/Guardian/FT/Economist/BBC/NPR news desks; Atlantic/New Yorker long-form) → specialized authoritative (ProPublica/KFF Health News/Stat News/Inside Climate News/Marshall Project) → use-with-caution (Politico/Axios/Vox/Slate/Hill) → partisan/clickbait (cite only as evidence of itself) → refuse (Daily Mail per Wikipedia 2017 ban, Breitbart, OAN, Sputnik/RT, Epoch Times, InfoWars). News-desk vs opinion-section is non-negotiable. Press-release-as-news is always a downgrade.
- **Technical/software:** official docs > maintainer blogs > conference talks > Stack Overflow accepted answers > random Medium articles. Recency matters more here.
- **Legal:** primary law > peer-reviewed law reviews > treatises > legal journalism. Jurisdiction-tag everything.
- **Medical:** Cochrane reviews > major-journal RCTs > observational > case reports > press releases (refuse). Preprints flagged.
- **Historical:** primary > peer-reviewed monographs > popular-history (downgrade if no citations).
- **Government/policy:** primary statutes/rulings/data > IG/CBO/GAO reports > advocacy "research" (always flag funder).
- **Think tanks:** always tag funder and lean before citing; treat as advocacy-with-research-veneer absent independent verification.

### 7.4 Part 3 — Anti-slop heuristics

- **AI slop signals** (May 2026 — actively worsening): hallucinated citations (cite looks plausible, doesn't exist or doesn't say what's claimed — verify by following the link), generic encyclopedic tone with zero domain specifics, suspiciously perfect symmetric structure, hedge-stacking ("it's important to note", "it's worth mentioning"), AI-vocabulary tells (delve, tapestry, navigate, in the realm of, multifaceted), em-dash overuse without semantic load, no concrete numbers/dates/places.
- **SEO slop signals:** "X: Everything You Need to Know" titles, "Top 10 X" listicles, schema-markup spam, content farms (same article re-skinned across domains), affiliate-link density, recently-registered domain with no editorial team page, autogenerated author bylines.
- **Bad-faith signals:** selective quotation (quote ends mid-clause; check the original), straw-man framing of opposition, motivated-reasoning patterns, undisclosed sponsorship, advocacy org presented as research org, source laundering (claim originates in low-tier source, gets relayed up to a higher-tier source which strips attribution), cherry-picking (single supportive RCT cited while contradicting meta-analysis ignored).
- **Astroturf/disinfo signals:** coordinated message timing, suspiciously-fresh "grassroots" sites, foreign-influence patterns (translate-quality artifacts, named-entity tells), known disinfo-network domains.

### 7.5 Part 4 — Cross-source verification rules

- Load-bearing claim + tier ≥3 source → require corroboration from independent tier ≤2 source or refuse the claim.
- Contested claim → require N≥2 independent sources of opposing perspectives if the topic is genuinely contested; explicitly mark with `> [!contested]` blocks.
- Single-source pages get frontmatter flag `single-source: true` so lint can find them.
- Source independence test: are the two sources actually citing the same original? If yes, count as one.

### 7.6 Part 5 — Operational checklist (used by ingest/grow)

```
Source acceptance check (two-pass):

Pass 1 — Source-type baseline:
- [ ] Type identified (peer-reviewed / news-wire / blog / forum / etc.)
- [ ] Baseline tier from Part 2

Pass 2 — Expertise & integrity adjustments:
- [ ] Expert-tells present? (concreteness, jargon, errata, voice) → adjust up
- [ ] Citation-graph: cited by canonical sources? → adjust up
- [ ] Author identifiable + verifiable history in domain? → adjust up
- [ ] Slop/bad-faith signals present? → adjust down or refuse
- [ ] If indie/non-credentialed: is this the deepest extant source on this specific topic? → consider tier 1-2 for that scope

Final tier: (1-5, with reasoning)
Result: ACCEPT (tier N) | ACCEPT-WITH-FLAG (reason) | REJECT (reason)
```

### 7.7 Part 6 — Indie / long-tail authoritative content

The world's best source on a narrow topic is often a single obsessive's blog, a GitHub issue thread, a kernel mailing list post, an `r/AskHistorians` answer, a 2008 phpBB forum thread, or a Usenet archive. Naive tiering rejects these. Wikipedia's "no self-published sources" rule is famously the wrong default for the long tail; the wiki must not repeat that mistake.

**Universal positive expertise signals:**
- Substantive concrete specifics — code, data, primary measurements, named edge cases.
- Domain jargon used correctly *without over-explaining for discoverability*.
- Self-corrections and updates over time (changelog, errata, "I was wrong about X").
- Hedging where genuinely uncertain; confident only where supported.
- Engages substantively with criticism in comments / replies / follow-ups.
- The "took 50+ hours to figure out" smell.
- Idiosyncratic voice — actual personality, not engagement-optimized tone.
- Cites primary sources, not aggregator chains.
- Off-the-beaten-path — often Google page 4+, slow site, old domain.
- Author admits "I don't know" where appropriate.

**Universal positive author signals:**
- Identifiable individual with verifiable history in the domain.
- Citation-graph evidence: cited by canonical sources, by Wikipedia, by published papers, by official docs, by other recognized experts.
- Long history (10+ years of consistent voice, Wayback Machine confirms).
- Often has day-job / open-source / academic / community recognition in the same domain.
- About page reveals concrete prior work, not generic bio.
- Peer-recognizable.

**Per-platform pattern guides:**

- **Personal blogs / Substacks.** Long-tail topical focus over years. Custom or older domain, simple design, low ad density. Patreon/Ko-fi (not advertising). Internal cross-linking. Substantive comments with author replies. Errata sections. Examples: gwern.net, dan luu, julia evans, fabien sanglard, dynomight.
- **GitHub issues / PRs.** Maintainer comments carry weight on their project. Long substantive design discussions. References to specific commits, code lines, RFCs. Issue linked from changelog or official docs = canonical. Closed with the canonical PR = canonical.
- **Mailing lists** (LKML, IETF, postgres-hackers). Recurring contributor with identifiable history. Quoted RFC/spec language. Thread leads to merged patch or standards document. Cited later by authoritative documents.
- **Reddit.** Subreddit moderation policy is the dominant signal. `r/AskHistorians`, `r/AskScience`, `r/badhistory` — moderated to require sources, can be tier 2 for their domain. Verified flair from peer recognition. Account history shows domain focus. Substantial comments with citations. Engagement from other recognized experts. Refuse unmoderated subreddits as factual sources; treat only as primary evidence of "what people in that community said".
- **Stack Exchange.** Highest-voted answer is usually decent, but the *most useful* answer is often a lower-voted detailed one by someone with high domain reputation. Site reputation matters — math/cs/tex.stackexchange skew expert; quora is mostly slop now.
- **Old forums / phpBB / Usenet.** Often the only place the canonical solution to some niche problem was ever written. Pre-SEO internet was qualitatively higher signal-to-noise. Cross-reference with citation graph — if a 2003 post is the source for a current Wikipedia citation, it's authoritative.
- **Hacker News / Lobsters.** Comments by named domain experts (often identifiable). Avoid treating top-of-thread as authoritative; mid-thread "actually I work on this" replies often the gold.
- **Discord/Slack/IRC.** Mostly unsearchable, but if linked: weight by who said it.
- **YouTube/podcasts.** Long-form interviews with domain experts can be primary sources. Treat host-only takes as commentary; verbatim expert statements as primary (with timestamp citation).

**The "obsessive expert" archetype.** Real category. Often technical practitioners, hobbyists, niche researchers. Don't optimize for traffic — optimize for being right. Often have day jobs in the field. Sometimes academics writing extensions of their formal work. The monomaniacs who became the only person who really knows something. *Exactly the sources to elevate.*

**The citation-graph elevator (most important rule).** If a non-credentialed source is cited by Wikipedia, by published papers, by official docs, by other recognized experts — strong tier-elevator. Reasoning rule: "if this source is the only place that explains X with this depth and concreteness, AND it shows expert-tells, AND it's cited by other sources I trust, treat it as authoritative for X."

**Anti-pattern flag: popular ≠ authoritative.** High traffic isn't a quality signal. The best source might have 200 readers and one deeply substantive comment chain. Conversely, a polished site at the top of Google may be a content-farm rewrite of someone else's earlier obscure post (source-laundering in the indie space).

### 7.8 What goes into `<wiki>/protocols/source-quality.md`

The skill assembles this file from the parts of `references/source-discrimination.md` relevant to the chosen domain plus the user's interview answers (allowlist/denylist/tier tolerance/verification threshold). It is shorter than the master playbook (~150-250 lines): the operational checklist, the tier model, the domain-relevant catalog excerpts, the indie-content reasoning rules, the user's allow/deny lists. Always consulted by `protocols/ingest.md` step 1 and `protocols/grow.md` step 3.

## 8. Error handling

- **Target dir collision.** Refuse if `<dir>/CLAUDE.md` exists; require explicit confirm.
- **Empty domain.** Re-prompt step 3.
- **No internet during interview step 4.** Skip the page-type-pack auto-suggest; offer free-form taxonomy.
- **WebSearch unavailable during a grow run.** Generated `protocols/grow.md` instructs the wiki to fall back to anchored/augment-only modes, never fabricate.
- **Malformed page-type pack from user customization.** Validate and re-ask.

## 9. Testing

Per current best practices, build evals first.

**Skill-level evals (3 minimum):**
1. Bootstrap a fresh wiki with no args. Confirm the interview asks all 10 steps and produces a valid tree.
2. Bootstrap with a topic phrase (`/forging-knowledge-wiki "rust async runtime internals"`). Confirm page-type pack auto-suggestion picks technical-software pack and source-discrimination surfaces relevant indie-source guidance.
3. Re-invoke against an existing wiki dir. Confirm it refuses without explicit confirmation.

**Generated-wiki evals (3 minimum):**
4. Open a freshly-bootstrapped wiki in a new Claude Code session. Confirm the wiki's CLAUDE.md auto-loads and the wiki understands its own protocols (ask: "what are your operating protocols?" — should list all 6).
5. Drop a high-quality source into `raw/`. Confirm `protocols/ingest.md` is followed, including source-quality acceptance check.
6. Run grow protocol cold: from an empty wiki, give a topic. Confirm WebSearch is gated by the source-acceptance checklist and the resulting raw/ entries carry tier metadata.

**Source-discrimination evals (3 minimum):**
7. Feed a known AI-slop article to the acceptance checklist. Confirm REJECT with slop signals cited.
8. Feed an obscure-but-authoritative blog post (e.g. one cited by Wikipedia in the relevant domain). Confirm ACCEPT at appropriate tier with expertise tells cited.
9. Feed a press release dressed as news. Confirm downgrade to "evidence of itself" tier.

## 10. Open considerations (deferred, not blocking implementation)

- **Frontiers file.** Optional `frontiers.md` for queued next-topics surfaced during grow runs. Picked during interview step 9 as opt-in.
- **Visual graph generation.** Could ship a script that builds a static graph view of the wiki for users who don't use Obsidian. Out of scope for v1.
- **Multi-wiki search.** If a user runs wyndam multiple times for adjacent domains, cross-wiki linking is undefined. v1 assumes one wiki per directory; cross-wiki integration is future work.

## 11. References (research underpinning this design)

- Andrej Karpathy, ["llm-wiki" gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) (April 2026): the originating pattern.
- Andy Matuschak, ["Evergreen notes"](https://notes.andymatuschak.org/Evergreen_notes): atomic, concept-oriented, own-words principles.
- Anthropic, [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (May 2026): progressive disclosure, frontmatter rules, references/ pattern.
- Anthropic, [Extend Claude with skills](https://code.claude.com/docs/en/skills) (May 2026): plugin skill paths, frontmatter fields including `${CLAUDE_SKILL_DIR}` and dynamic context injection.
- Wikipedia [Reliable Sources / Perennial Sources (RSP)](https://en.wikipedia.org/wiki/Wikipedia:Reliable_sources/Perennial_sources): consensus tiering for news/web sources used as one input to Part 2.
- Cochrane evidence pyramid: medical-source tiering used in Part 2.

<!-- End of design. -->
