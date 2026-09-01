---
name: forging-knowledge-wiki
description: Scaffolds a new Karpathy-style LLM knowledge wiki for a chosen domain. Conducts a domain-tuning interview, then writes a self-sufficient wiki tree (CLAUDE.md schema, protocols/, raw/, wiki/, index.md, log.md) that the user maintains afterward. Use when the user wants to start a new knowledge base, build a personal wiki, set up an LLM-maintained knowledge wiki, or create a domain-specific reference repo. Triggers on phrases like "new wiki", "knowledge base", "second brain", "set up a wiki for X", "Karpathy wiki".
argument-hint: "[topic-or-path]"
allowed-tools: Read Write Glob Grep Bash WebSearch
---

# Forging a Knowledge Wiki

## What this skill does

This skill scaffolds a Karpathy-style LLM knowledge wiki for one specific domain. You run a 10-question interview to lock down the domain, voice, scope, source policy, and growth posture, then generate a self-sufficient wiki tree at a target directory: a `CLAUDE.md` schema, nine protocol files under `protocols/`, `raw/` for artifacts and `notes/` for model-authored commentary, an empty `wiki/` for pages, plus `STATE.md`, `index.md`, `log.md`, and a human-facing `README.md` — then puts the tree under version control with a bootstrap commit. The generated wiki maintains itself afterward via its own `CLAUDE.md` — this skill exits cleanly after handoff and does not loop. One run produces one wiki.

## When to use it (and when NOT)

**Use it when the user wants to:**
- Start a new knowledge base from scratch (`"new wiki"`, `"set up a wiki for X"`).
- Build a personal second brain or a domain-specific reference repo.
- Bootstrap a Karpathy-style LLM-maintained wiki.
- Stand up the scaffolding before dropping source material into `raw/`.

**Do NOT use it for:**
- Editing or maintaining an existing wiki — the generated `CLAUDE.md` plus `protocols/` already drives that work.
- One-off research tasks — use `/loop`, WebSearch, or another targeted skill.
- Generating a single document — building a whole wiki tree to produce one page is overkill.
- Re-bootstrapping a directory that already has a `CLAUDE.md` — refuse unless the user explicitly re-confirms.

## How it works at a glance

```
$ARGUMENTS → preflight → 10-step interview (AskUserQuestion + reference files)
           → user confirmation summary
           → schema + protocols generation (template substitution + assembly recipe)
           → mkdir + Write tree to target dir
           → fetch the seed sources into raw/
           → git init + bootstrap commit
           → render tree + handoff message → exit
```

Three properties hold throughout:

- **Lazy reference loading.** The 15 reference files load only when their step needs them. Step 1 loads zero files. Step 4 loads page-type-packs and (optionally) seed-research-techniques. The full source-discrimination playbook only loads at step 5 and again at generation step 4. This keeps the working context tight.
- **No write before confirmation.** Nothing touches disk until generation step 1 (the confirmation summary) is acknowledged.
- **No maintenance loop.** The skill exits the moment the handoff message prints. The wiki maintains itself afterward via its own `CLAUDE.md` and `protocols/`.

## Required tools

- **Read** — load this skill's reference files (lazy, per-step) and read the design spec when the user asks why the skill behaves a certain way.
- **Write** — write every generated file in the wiki tree. One Write call per file; never batch.
- **Glob** — discover existing files in the target directory before writing. Used at step 2 to detect a `CLAUDE.md` collision and at the end of generation step 7 to confirm every expected file is on disk.
- **Grep** — verify wikilink targets exist after generation by grepping `<target>` for each `[[link]]` token; cross-check page-type-pack trigger phrases against the user's domain answer at step 4.
- **Bash** — `mkdir -p` at generation step 6 for the directory structure; `curl` for the seed artifacts at generation step 11 and `git init` plus the bootstrap commit at step 12; final `tree` (or `find -maxdepth 3`) at handoff to render the result.
- **WebSearch** — used by the *generated* wiki's `protocols/grow.md` at runtime. The interview itself only calls WebSearch once, optionally, at step 4 for a small preview to validate the page-type-pack suggestion. If WebSearch is unavailable, skip the preview cleanly per the failure mode table.
- **AskUserQuestion** (built-in) — every interview step that has discrete options (steps 4, 6, 8, 10, plus the optional frontiers prompt) uses this. Open-prompt steps (3, 5 sub-questions, 7, 9) use a normal user-input turn.

## The 10-step interview

Throughout the interview, load `references/domain-tuning-interview.md` for the canonical question phrasing. Other reference files load on-demand as called out below.

### Step 1 — Preflight

**Goal:** know what the user gave you and what is still missing.

Parse `$ARGUMENTS`. Three cases:

- Looks like a path (contains `/`, `~`, or a known directory prefix) → candidate target directory; still need a domain phrase.
- Looks like a topic phrase (free text) → candidate domain; still need a target directory.
- Empty → ask for both at once.

Do not proceed until you have at least a candidate domain phrase. Hold the candidate path in working memory; do not write anything yet.

*References loaded:* none yet.

### Step 2 — Confirm target directory

**Goal:** lock the write target before anything else.

Default to `./<slug-of-domain>`, lowercased and dash-separated. Use Glob to check `<target>/CLAUDE.md`. Three outcomes:

- Path is empty or does not exist → confirm with the user and continue.
- Path exists but no `CLAUDE.md` → confirm with the user that adding wiki files alongside their content is OK.
- `CLAUDE.md` exists → refuse. Require the user to type an explicit overwrite phrase (for example, `overwrite <slug>`) before continuing. Do not soften this check.

If you cannot write to the directory at all, abort with a clear error. Never proceed past this step on a path you cannot reach.

*References loaded:* none.

### Step 3 — Domain capture

**Goal:** get the canonical domain statement that lands in the schema verbatim.

Ask the question from `references/domain-tuning-interview.md` Step 3. Store the answer exactly as the user wrote it — this string substitutes into the `{{DOMAIN_NAME}}` and `{{DOMAIN_INTENT}}` markers of `schema-template.md`, into the bootstrap line of `log.md`, and into the README. If the answer is one or two words, ask one follow-up to expand into a sentence. If it is empty, re-prompt with a concrete example; never infer.

*References loaded:* `references/domain-tuning-interview.md`.

### Step 4 — Page-type pack

**Goal:** pick a starter taxonomy of page types so the wiki has a shape from day one.

Load `references/page-type-packs.md`. Walk each pack's trigger phrases against the user's domain answer (case-insensitive). Score by phrase hits; if two packs tie, apply the tie-breaker rule documented at the top of `page-type-packs.md`. If the optional preview research is on, fire a single WebSearch using the query design in `references/seed-research-techniques.md` to confirm the pack matches what people actually publish in this domain — stop the moment the diversification rule is met or three results agree, whichever comes first.

Present three options via AskUserQuestion: accept the suggested pack, customize it (add or drop page types), or roll your own from scratch. Store the final list of page types and which pack they came from — both the schema and the page-types protocol need this.

*References loaded:* `references/page-type-packs.md`, optionally `references/seed-research-techniques.md`.

### Step 5 — Source policy

**Goal:** define what counts as a trustworthy source for this domain. The source-quality protocol cannot be assembled without this.

Load `references/source-discrimination.md`. Identify the catalogs in Part 2 that match the chosen pack via the pack→catalog mapping at the top of the source-discrimination file. Surface those catalogs to the user as starting points, not as defaults — the user picks.

Run sub-questions (a) through (h) from `references/domain-tuning-interview.md` Step 5. Capture every answer; do not collapse them into a single paragraph. Answers (a)–(e) each map to a different injection point in the assembled `protocol-source-quality.md`. The last three go elsewhere and are easy to lose: (f) retrieval channels fills `{{RETRIEVAL_CHANNELS}}` in `protocol-ingest.md`, (g) seed sources drives generation step 11, and (h) supersession appends to the (e) epistemic flags.

*References loaded:* `references/source-discrimination.md`, `references/domain-tuning-interview.md`.

### Step 6 — Source posture

**Goal:** decide how aggressively the wiki elevates indie or non-mainstream sources over institutional ones.

Ask Step 6 from the interview file. Store the choice as one of the documented enum values (institutional-first, balanced, indie-elevating). Do not invent a fourth option. The choice gates which Part 5 elevation patterns from `source-discrimination.md` get copied into the assembled source-quality protocol — institutional-first copies the conservative pattern set, indie-elevating copies the full set, balanced copies the middle subset.

### Step 7 — Scope guardrails

**Goal:** capture the in-scope / out-of-scope boundary in the user's own words.

Open prompt per interview file Step 7. Two questions: what is in scope, what is explicitly out. Store both answers verbatim and substitute them unchanged into the schema's scope section. Do not paraphrase, do not "improve" the wording, do not add bullet structure the user did not write. If the answer is unclear, ask one follow-up; do not rewrite. The lint protocol later checks new pages against this boundary, so the wording matters.

### Step 8 — Voice

**Goal:** lock the prose voice that every wiki page must follow.

Ask Step 8 from the interview file. The four options each ship with a short style sample — show the samples in full, do not summarize them. The user picks one. Store the chosen voice key (it is a short identifier like `terse-technical` or `narrative-essayist`, defined in the interview file).

Both the schema and `protocol-page-types.md` reference this key when generating new pages. The lint protocol uses it to flag pages that drift from the voice.

### Step 9 — Vocabulary anchors

**Goal:** capture the canonical terms the wiki should always use, and the synonyms it should normalize against them.

Open prompt per interview file Step 9. Aim for 5–10 anchor terms; if the user offers fewer, accept it (do not pad) — the table is seed vocabulary, and after bootstrap a term earns its row at ≥3 pages, with a consolidation trigger at 20 rows. For each anchor, ask whether there are competing synonyms in the field — store both. The result is a small mapping like `{anchor: [synonym1, synonym2]}` that the ingest and lint protocols use to normalize incoming material.

Never invent canonical vocabulary the user did not approve, even if a synonym seems "obviously" wrong. The user owns the wiki's language.

### Step 10 — Growth posture

**Goal:** decide how the wiki expands when new material arrives.

Three options per interview file Step 10 (conservative, balanced, aggressive — exact phrasing in the interview file, with descriptions of what each means in practice). Store the choice. The `protocol-grow.md` template branches on this value:

- conservative → grow only when new sources back a new claim with high confidence.
- balanced → grow when new sources back a claim with moderate confidence; flag for review.
- aggressive → grow eagerly; lint sweeps catch low-confidence claims later.

### Optional — Frontiers

If the user opts in (per the interview file's Optional section), capture a short list of "open questions" or "known unknowns" the wiki should track. These get written to `frontiers.md` at the wiki root. If the user declines, capture nothing and leave the queue empty — but the file is still generated, because the evidence protocols record `BLOCKED` sources and `NEEDS-ARTIFACT` entries there whatever the user answered here.

### Worked example — what a single run looks like

A concrete call to anchor the flow. The user runs `/forging-knowledge-wiki "espresso extraction"`.

- **Step 1.** `$ARGUMENTS` is `"espresso extraction"`. That looks like a topic phrase, not a path. Candidate domain: `espresso extraction`. Candidate path: `./espresso-extraction`.
- **Step 2.** Glob shows no `./espresso-extraction/CLAUDE.md`. Confirm path with the user.
- **Step 3.** Load interview file. Ask Step 3. User answers: `"the science and craft of pulling espresso shots — grind, dose, pressure, temperature, taste"`. Stored verbatim.
- **Step 4.** Load page-type-packs. None of the eight specialized packs has a trigger phrase that matches "espresso extraction" cleanly, so the skill falls through to the `general-research` pack (the documented fallback when no other pack's triggers fire). Optional WebSearch preview confirms common page types in espresso writing. AskUserQuestion: user accepts.
- **Step 5.** Load source-discrimination. The pack→catalog map points at the food-and-craft catalogs. Surface them. Run sub-questions a–h; user names a few trusted publications and a roaster's blog, has open web plus a browser but no logins, and names one seed: a PDF of the 2020 extraction-yield trial.
- **Steps 6–10.** Source posture: balanced. Scope: in = extraction physics, taste outcomes; out = espresso machine repair. Voice: technical-with-tasting-notes. Vocab: dose, yield, ratio, channeling, pre-infusion. Growth: balanced.
- **Optional.** User adds two frontier questions about pressure profiling.
- **Generation.** Confirmation summary echoes everything. User confirms. Schema, eight protocols, source-quality assembly, Obsidian check, mkdir, writes, gitkeeps, STATE/index/log/README, the seed PDF curled into `raw/` with its sidecar, then `git init -b main` and one bootstrap commit. Tree rendered. Handoff message points at the missing remote, at `raw/`, and at the `grow this wiki on <topic>` invocation. Exit.

The resulting tree looks like:

```
espresso-extraction/
├── CLAUDE.md
├── README.md
├── STATE.md         # the handoff — bounded, overwritten, never appended to
├── frontiers.md    # BLOCKED sources and NEEDS-ARTIFACT queue — always present
├── index.md
├── lint-queue.md   # what a query surfaced and would not resolve inline
├── log.md          # the period index — one line per month, never entries
├── log/
│   └── 2026-09.md  # the entries, one file per calendar month
├── protocols/
│   ├── evidence.md
│   ├── grow.md
│   ├── ingest.md
│   ├── lint.md
│   ├── page-types.md
│   ├── query.md
│   ├── session.md
│   ├── source-quality.md
│   └── truth-audit.md
├── notes/            # model-authored commentary — never citable
│   ├── .gitkeep
│   ├── audits/       # truth-audit batch reports
│   ├── lint/         # one lint report per run, including the clean ones
│   └── verify/       # one .verify.md per audited page
├── raw/              # artifacts only — bytes from outside the model
│   ├── .gitkeep
│   ├── 2020-yield-trial.pdf          # the seed, fetched at step 11
│   └── 2020-yield-trial.pdf.prov.yml # no sidecar, no citation
├── scripts/
│   ├── evidence-gate.py    # same checks, as a PreToolUse hook
│   └── evidence-lint.py
└── wiki/
    └── .gitkeep
```

Total run: roughly 10 user turns, ~15 reference reads, one confirmation, then the writes.

## Generation phase (step 11)

Execute these in order. Do not skip a step. Do not reorder. Each step's output is the next step's input.

1. **Confirmation.** Render the confirmation summary defined in `references/domain-tuning-interview.md` (Confirmation Summary section). It echoes every captured answer back to the user in a single block. Wait for an explicit confirm before any file is touched. If the user wants to revise an answer, jump back to that step and re-run only that question.

2. **Schema substitution.** Load `references/schema-template.md`. Substitute all 10 markers (`{{DOMAIN_NAME}}`, `{{DOMAIN_INTENT}}`, `{{SCOPE_IN}}`, `{{SCOPE_OUT}}`, `{{VOICE_PARAGRAPH}}`, `{{VOCAB_TABLE}}`, `{{SOURCE_POLICY_ANSWERS}}`, `{{PAGE_TYPE_TABLE}}`, `{{GROWTH_POSTURE}}`, `{{DATE}}`) using the captured answers. If any answer is missing, do not invent a value — return to the corresponding interview step and re-ask.

3. **Protocol substitution.** Load each `references/protocol-*.md` template in turn: `protocol-evidence.md`, `protocol-session.md`, `protocol-ingest.md`, `protocol-grow.md`, `protocol-lint.md`, `protocol-truth-audit.md`, `protocol-query.md`, `protocol-page-types.md`. Each template ships its own substitution table at the top — follow that table exactly. `protocol-evidence.md` goes first: its six-precondition table is copied verbatim into the schema's Evidence contract section, and the other seven protocols check against it. Do not reuse a marker across templates without checking that table.

4. **Source-quality protocol assembly.** `protocol-source-quality.md` is not a single template — it is a recipe. Follow it:
   - Load `references/source-discrimination.md`.
   - Copy the tiering model and Parts 1, 4, 5, and 6 verbatim into the output. All five are universal: without the tiering model and Part 1 every later "tier 2", "primary", "secondary" in the file is unanchored.
   - Copy the Part 2 catalogs that match the chosen pack (use the pack→catalog mapping at the top of `source-discrimination.md`).
   - Copy the AI-slop and bad-faith subsections from Part 3 unconditionally; the SEO-slop subsection when the domain is consumer-facing.
   - Copy the disinfo and astroturf subsections from Part 3 only if the domain calls for them (politics, public health, security, finance — see the trigger list in the recipe).
   - Inject the user's Step 5 sub-answers (a–e) into the marked policy slots.
   - Apply Part 5 elevation patterns gated by the Step 6 source posture.
   - Regenerate the TOC, then `wc -l` the result and check it against the `assembled length:` band in the recipe. Outside the band, the assembly is wrong — re-assemble rather than trimming the prose to fit.

5. **Obsidian compliance check.** Load `references/obsidian-conventions.md`. Verify two things on the generated `CLAUDE.md` (and on every protocol file): the frontmatter matches the documented standard, and every wikilink uses the documented `[[target]]` or `[[target|alias]]` syntax. Fix violations before any write hits disk.

6. **Create directories.** Run `mkdir -p <target>/raw <target>/notes <target>/notes/lint <target>/notes/audits <target>/notes/verify <target>/notes/research <target>/wiki <target>/protocols <target>/scripts <target>/log <target>/.claude` via Bash. Verify each directory exists before writing into it. `raw/` holds artifacts only, `notes/` holds model-authored commentary, `scripts/` holds the generated `evidence-lint.py`. The four `notes/` subdirectories are where `protocols/lint.md`, `protocols/truth-audit.md` and `protocols/grow.md` file their reports, audit records and delegated-research reports — made here rather than on first write, for the reason step 9 states.

7. **Write files.** Use Write to create, in this order:
   - `<target>/CLAUDE.md` — the substituted schema.
   - `<target>/protocols/evidence.md`, `session.md`, `ingest.md`, `grow.md`, `lint.md`, `truth-audit.md`, `query.md`, `page-types.md`, `source-quality.md` — the substituted protocols.
   - `<target>/frontiers.md` — always. The opt-in at the optional step governs whether *grow* queues next-topics here; it does not govern the file, because `protocols/ingest.md` records `BLOCKED` sources in it and `protocols/evidence.md` queues `NEEDS-ARTIFACT` there on every run. Header only when the user declined the queue: `# Frontiers — <domain>`.

   - `<target>/scripts/evidence-lint.py` and `<target>/scripts/evidence-gate.py` — copied **verbatim** from `assets/`. No substitution: they are domain-agnostic and must stay byte-identical across wikis so a fix reaches every one of them.
   - `<target>/.claude/settings.json` — registers `evidence-gate.py` as a `PreToolUse` hook on `Write|Edit`, per the header comment in that file.

   If any Write fails, stop and surface the failure. Do not partial-bootstrap.

8. **Pin empty dirs.** Write `.gitkeep` to `<target>/raw/.gitkeep`, `<target>/notes/.gitkeep`, `<target>/notes/lint/.gitkeep`, `<target>/notes/audits/.gitkeep`, `<target>/notes/verify/.gitkeep`, `<target>/notes/research/.gitkeep`, and `<target>/wiki/.gitkeep` so version control retains the empty directories. A directory git does not carry is a directory the next clone does not have, which is the same absence step 9 is about.

9. **Initialize logs and state.** Write `<target>/index.md` with a single starter heading (`# Index`) and an empty unordered list — it is regenerated from page frontmatter afterward, never appended to. Write `<target>/log.md` as the period index: a `# Log` heading and one line pointing at the current month, `- [YYYY-MM](log/YYYY-MM.md)`. Write `<target>/log/YYYY-MM.md` with the first entry: `## [YYYY-MM-DD HH:MM] bootstrap | wiki initialized for <domain> | <one-line domain intent>`. Use the actual current timestamp and month; do not leave the placeholders. The wiki starts rotated, so no session ever has to decide to rotate it. Write `<target>/STATE.md` from the skeleton in `protocol-session.md` — Objective is the domain intent, "What landed" is the bootstrap, "Next action" is the first move from the handoff message. A wiki whose first session has to invent `STATE.md` is a wiki whose first session does not have one.

   Write `<target>/lint-queue.md` with a `# Lint queue — <domain>` heading and nothing else. `protocols/query.md` appends a line here whenever a question surfaces a contradiction it will not resolve inline.

   **Every file a protocol writes into is created here, empty, rather than on first write.** "Create it if missing" is how a file comes never to exist: the branch is taken only by a session that got far enough to need it, and every session before that leaves no trace of the gap. `lint-queue.md` was promised that way and was never created once across 3,154 field files, with nothing noticing. `scripts/evidence-lint.py` warns for each of these paths that is absent, so a bootstrap that skips one is caught by the wiki's first lint rather than by the session that finally needed the file.

10. **Human README.** Write `<target>/README.md` for a human visitor (not for the LLM). Three short paragraphs: what this wiki is, who it is for, how to use it (point to `CLAUDE.md` for the LLM-facing schema and to `protocols/` for the workflow definitions).

11. **Acquire the seed sources.** For each locator captured at step 5g, fetch the bytes with Bash — `curl -fL <url> -o <target>/raw/<slug>.<ext>` — and write the `raw/<file>.prov.yml` sidecar beside it per the spec in `protocol-ingest.md`, with `obtained-by: curl` and the real `bytes` and `sha256`. Use Bash, not a summarizing fetch: `raw/` holds the bytes as fetched, and a summary is a model's reading of a page, not the page. If a fetch fails, work the acquisition ladder in the generated `protocols/ingest.md` — the ladder is written for exactly this, and this is its first use. **At least one real artifact must be on disk before the handoff prints.** If the user named no seeds at 5g, skip this step; `raw/` stays empty and the handoff says so.

12. **Initialize version control.** Run `git rev-parse --show-toplevel` from `<target>`. If it names an enclosing repo, do **not** nest a second one — report which repo the wiki joined and leave the tree for that repo's next commit. Otherwise run `git init -b main` (older git: `git init` then `git branch -m main`, so the branch matches the `origin/main` assertion in `protocols/session.md`), then `git add -A` and commit as `bootstrap: <domain> wiki`. This step is last because the commit must cover the whole tree, README and `STATE.md` included. Version control is not a posture the wiki may decline: a wiki whose first session has to decide whether it is a repo decides late, if ever.

### Substitution markers — quick reference

The schema template carries 10 markers. Map each to its interview source so nothing is missed:

| Marker | Source |
| --- | --- |
| `{{DOMAIN_NAME}}` | Step 3 verbatim — short noun phrase used as the H1 title |
| `{{DOMAIN_INTENT}}` | Step 3 — 2–3 sentence intent statement: what the wiki is for and who its imagined reader is |
| `{{SCOPE_IN}}` | Step 7 verbatim — the in-scope block |
| `{{SCOPE_OUT}}` | Step 7 verbatim — the out-of-scope block |
| `{{VOICE_PARAGRAPH}}` | Step 8 — voice paragraph (tone, density, formality, person, idiosyncrasies) keyed off the chosen voice |
| `{{VOCAB_TABLE}}` | Step 9 anchor → synonyms mapping rendered as a markdown table (`term \| definition \| preferred-spelling \| aliases-to-rewrite`) |
| `{{SOURCE_POLICY_ANSWERS}}` | Step 5 sub-answers a–e, summarized per the template |
| `{{PAGE_TYPE_TABLE}}` | Step 4 final list (after accept / customize / roll-your-own), rendered as the page-type taxonomy table |
| `{{GROWTH_POSTURE}}` | Step 10 — growth posture paragraph (gap-filling cadence, stop conditions) keyed off the chosen enum |
| `{{DATE}}` | Current system date at generation, `YYYY-MM-DD` |

If any source is missing at substitution time, return to that interview step and re-ask. Do not invent.

## Handoff (steps 13–14)

**Gate — do not print the handoff until at least one real artifact is on disk**, unless the user named no seed sources at step 5g. Check `raw/` before rendering anything. If seeds were named and none of them landed, say which rungs of the ladder were tried and stop; do not hand off a wiki whose pole-star document was never fetched, which is precisely what happened in the field. `raw/*.md` does not count — an artifact is bytes from outside the model.

Render the resulting tree with Bash. Prefer `tree <target> -L 3 -a -I .git` if available; fall back to `find <target> -maxdepth 3 -print | sort`. Show the tree to the user verbatim — it is proof of work.

Then print a short "what to do next" paragraph covering the three real next moves:

1. Set a remote. If `git remote -v` is empty, ask once for a URL, then run `git remote add origin <url>` and `git push -u origin main`. Never invent a URL and never create the repository on the user's behalf. If they decline, say it plainly: with no remote the whole history sits on one disk, and every close in `protocols/session.md` reports "no remote" until one exists.
2. Drop more source documents (PDFs, web pages, notes) into `<target>/raw/` alongside the seeds fetched at step 11 — or, if `raw/` is empty because no seeds were named, say so plainly: the wiki has nothing to build outward from yet and its first grow run will be pure auto-research. The next time the user runs the wiki's ingest workflow, whatever is in `raw/` gets processed into pages under `wiki/`.
3. Open Claude Code with `<target>` as the working directory and ask `"grow this wiki on <topic>"`. That invokes the generated `protocols/grow.md`, which handles seed research, source vetting, and page creation autonomously.

**Exit cleanly.** The skill does **not** enter a maintenance loop, does **not** poll the wiki, and does **not** monitor `raw/` for new files. The generated `CLAUDE.md` is the single point of control from this point on. Any further work happens inside the wiki directory under its own schema and protocols, not under this skill.

## Hard rules (do these every time)

- Never write outside the target directory the user confirmed at step 2.
- Never overwrite an existing `CLAUDE.md` without explicit re-confirmation.
- Never make a substitution if the corresponding interview answer is missing — re-ask the step instead.
- Never invent canonical vocabulary the user did not approve.
- Never skip the source-policy step (step 5). The source-quality protocol is non-optional.
- Never claim a generated wiki page is sourced when no `raw/` document backs the claim.
- Never proceed past step 1 if the target directory does not exist or cannot be written to.
- Never nest a git repository inside an existing one — check `git rev-parse --show-toplevel` before `git init`.
- Never print the handoff for a wiki whose named seed sources are not on disk. A wiki that starts empty because the user said so is fine; one that starts empty because a fetch quietly failed is the field's own opening mistake.

### Concrete anti-patterns

These behaviors fail the skill even when the rules above are technically followed:

- Asking all 10 interview questions in one batch. Each step is a separate AskUserQuestion call so the user can revise mid-flow.
- Auto-suggesting a page-type pack with no preview research and no tie-breaker. Show your work.
- Treating Step 7 (scope) as a chance to "improve" the user's wording. Substitute verbatim.
- Skipping generation step 5 (Obsidian compliance) because the templates "should" be valid. Verify every time.
- Writing files before generation step 1 (the confirmation summary) is acknowledged.

## Failure modes and recovery

| Scenario | Response |
| --- | --- |
| Target dir collision (`CLAUDE.md` already present) | Refuse the run. Show the user the path of the existing `CLAUDE.md` and require an explicit `--force`-style confirmation phrase at step 2 before any write proceeds. Do not soften the prompt. |
| Empty domain answer at step 3 | Re-prompt with a concrete clarification example drawn from the page-type-packs trigger list. Do not infer a domain from `$ARGUMENTS` alone. |
| No internet during step 4 (preview research) | Skip the auto-suggest preview entirely. Present the full pack list to the user and offer the free-form taxonomy option. Note in the wiki's current log period (`log/YYYY-MM.md`) that the preview was skipped. |
| WebSearch unavailable during a later grow run (handled by generated wiki) | The generated `protocols/grow.md` instructs the wiki to fall back to anchored / augment-only modes — never fabricate. This is a property of the generated wiki, not this skill, but verify the fallback language is intact in `protocol-grow.md` before writing it. |
| Malformed page-type pack from user customization | Validate the structure (each entry needs a name, a one-line description, and at least one trigger phrase). Re-ask the step if invalid. Do not "fix" the user's input silently. |
| Reference file missing or unreadable | Refuse to proceed. Surface exactly which file is missing, suggest re-installing the plugin, and offer to abort the run. Never substitute a missing reference with an invented one. |
| A named seed source cannot be fetched (step 11) | Work the acquisition ladder in the generated `protocols/ingest.md` rung by rung. If it bottoms out, name the rungs tried and ask the user to supply the file. Do not substitute an adjacent source, do not lower the tier, and do not print the handoff — the ladder's own rule, applied to its first use. |
| Target directory already inside a git repo | Skip `git init` — a nested repo is silently ignored by the parent's `add`. Name the enclosing repo's root in the handoff and leave the tree for that repo's next commit. |
| `git` unavailable, or the bootstrap commit fails (no `user.email`) | Keep the written tree; it is still a usable wiki. Report the exact command that failed and point at the "Not a git repository yet" row in `protocols/session.md` as the recovery path. Never set a git identity on the user's behalf. |

## Reference files (lazy-loaded)

Progressive disclosure is the rule. Load each file only at the step that needs it; do not pre-load. The table below mirrors the file structure exactly — 15 files, no more, no less.

| File | Contains | Loaded when |
| --- | --- | --- |
| `references/protocol-evidence.md` | The six-precondition evidence contract every other protocol checks against, plus what is mechanically enforced and what is `[norm — not enforced]` | Generation step 3, first of the protocol templates |
| `references/protocol-session.md` | Template for `<wiki>/protocols/session.md` — open ritual, `STATE.md`, crash marker, close ritual with the push and the no-state-outside-the-wiki rule | Generation step 3, immediately after `protocol-evidence.md` |
| `references/domain-tuning-interview.md` | Question banks for all 10 interview steps, plus the optional frontiers prompt and the confirmation summary template | Throughout the interview, as each step needs precise question phrasing |
| `references/page-type-packs.md` | 8 starter page-type taxonomies with trigger phrases and a tie-breaker rule | Step 4, when matching domain to pack |
| `references/source-discrimination.md` | Master playbook for source quality + indie elevation; six parts including catalogs, slop detection, and elevation patterns | Step 5, then again during generation step 4 (to assemble protocol-source-quality.md) |
| `references/schema-template.md` | Master template for `<wiki>/CLAUDE.md` with 10 substitution markers | Generation step 2 |
| `references/protocol-ingest.md` | Template for `<wiki>/protocols/ingest.md` (intake of `raw/` material) | Generation step 3 |
| `references/protocol-grow.md` | Template for `<wiki>/protocols/grow.md` (autonomous expansion) | Generation step 3 |
| `references/protocol-lint.md` | Template for `<wiki>/protocols/lint.md` — the mechanical half: sizes, links, orphans, drift, and the report file | Generation step 3 |
| `references/protocol-truth-audit.md` | Template for `<wiki>/protocols/truth-audit.md` — the seven epistemic checks, the five properties that make an audit one, and the `.verify.md` record | Generation step 3, immediately after `protocol-lint.md` |
| `references/protocol-query.md` | Template for `<wiki>/protocols/query.md` (in-wiki search and answer) | Generation step 3 |
| `references/protocol-page-types.md` | Template for `<wiki>/protocols/page-types.md` (page-shape definitions) | Generation step 3 |
| `references/protocol-source-quality.md` | Recipe + template for `<wiki>/protocols/source-quality.md` | Generation step 4 (assembly recipe) |
| `references/obsidian-conventions.md` | Wikilinks, frontmatter, Dataview patterns | Generation step 5 (verification) |
| `references/seed-research-techniques.md` | Auto-research query design + diversification + stop conditions | Step 4 (optional preview research) |

Separately, `assets/` holds two executables — `evidence-lint.py` and `evidence-gate.py`. They are never loaded into context and never substituted; generation step 7 copies them verbatim into `<target>/scripts/`.

## What this skill deliberately does NOT do

- **Ongoing ingest / lint / query maintenance.** Handled by the generated wiki's own `CLAUDE.md` and the protocols under `<target>/protocols/`, not by this plugin. Once the handoff message prints, this skill has no further role.
- **Cross-wiki linking.** This scaffolder assumes one wiki per directory. If the user wants multiple linked wikis, they bootstrap each one separately and link manually.
- **Graph view generation.** Obsidian provides this natively against the wiki's wikilink structure. The skill writes correct wikilinks; the visualization is the editor's job.
- **Multi-wiki search.** Out of scope for v1. Search happens inside one wiki at a time via the generated `protocols/query.md`.

When in doubt, refer to docs/superpowers/specs/2026-05-13-knowledge-wiki-skill-design.md for the design rationale, and docs/superpowers/plans/2026-05-13-knowledge-wiki-forge-skill.md for the implementation history.
