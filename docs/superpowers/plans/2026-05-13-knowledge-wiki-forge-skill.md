# Knowledge Wiki Forge Skill — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.
>
> **Read first:** This plan implements the design at `docs/superpowers/specs/2026-05-13-knowledge-wiki-skill-design.md`. The spec is the authoritative source for content; the plan is the authoritative source for sequence, file paths, and validation. Refer to `<spec §N>` notation throughout to find substantive content for each file.

**Goal:** Build the wyndam plugin's single skill — `forging-knowledge-wiki` — a one-shot Karpathy-style wiki forge with rigorous source discrimination and indie-content elevation.

**Architecture:** One skill at `skills/forging-knowledge-wiki/SKILL.md` (lean orchestrator, ~300-450 lines) plus 12 reference files in `skills/forging-knowledge-wiki/references/` (loaded on demand for true progressive disclosure). The skill conducts a 10-step interview, then generates a self-sufficient wiki tree at a user-chosen path. After bootstrap, wyndam disengages.

**Tech Stack:** Markdown-only (no scripts inside the skill). Bash + `yq` for structural validation. Skill uses Claude's native tools: Read, Write, Glob, Grep, Bash, WebSearch, AskUserQuestion.

---

## File Structure

**Already exists:**
- `.claude-plugin/plugin.json` — plugin manifest, points to `./skills/`
- `LICENSE`
- `docs/superpowers/specs/2026-05-13-knowledge-wiki-skill-design.md` — design spec

**To create:**
- `tests/validate-plugin-structure.sh` — structural validator (executable bash)
- `tests/evals.md` — manual eval scenarios from <spec §9>
- `skills/forging-knowledge-wiki/SKILL.md` — main skill, the interview + scaffold orchestrator
- `skills/forging-knowledge-wiki/references/source-discrimination.md` — the master playbook for source quality + indie detection (largest file, ~400-600 lines)
- `skills/forging-knowledge-wiki/references/page-type-packs.md` — domain catalogs
- `skills/forging-knowledge-wiki/references/domain-tuning-interview.md` — extended interview prompts
- `skills/forging-knowledge-wiki/references/schema-template.md` — master template for generated `<wiki>/CLAUDE.md`
- `skills/forging-knowledge-wiki/references/protocol-ingest.md` — template for `<wiki>/protocols/ingest.md`
- `skills/forging-knowledge-wiki/references/protocol-grow.md` — template for `<wiki>/protocols/grow.md`
- `skills/forging-knowledge-wiki/references/protocol-lint.md` — template
- `skills/forging-knowledge-wiki/references/protocol-query.md` — template
- `skills/forging-knowledge-wiki/references/protocol-page-types.md` — template
- `skills/forging-knowledge-wiki/references/protocol-source-quality.md` — template (specialized from source-discrimination.md + interview answers)
- `skills/forging-knowledge-wiki/references/obsidian-conventions.md` — wikilinks, frontmatter, Dataview
- `skills/forging-knowledge-wiki/references/seed-research-techniques.md` — how to do auto-research without seed sources

**Layout principle:** All references one level deep from SKILL.md per current best practices (no nested `references/protocol-templates/` subdirs).

---

## Conventions

**Commit prefix:** Use conventional commits: `feat:`, `chore:`, `docs:`, `test:`. Each task ends with one commit.

**Markdown style:** GitHub-flavored. Sentence-case headings. Use `> [!note]`, `> [!warning]`, `> [!contested]` callouts where the spec calls for them. No emojis unless the spec calls for them (it does not).

**TOC requirement:** Any reference file >100 lines must start with a `## Contents` block listing top-level sections. Per current best practice (one-level-deep references), don't link from references to other references — link back up to SKILL.md or down to inline anchors only.

**Validation:** After writing each file, run `bash tests/validate-plugin-structure.sh` and confirm it reports zero errors for that file.

---

## Phase 1 — Tooling

### Task 1: Create the structural validator

**Files:**
- Create: `tests/validate-plugin-structure.sh`

The validator confirms structural invariants the plan relies on. It must be runnable at any point in the build and report what's missing vs. what's malformed.

- [ ] **Step 1: Create the tests directory and write the validator script**

Write `tests/validate-plugin-structure.sh`:

```bash
#!/usr/bin/env bash
# Structural validator for the wyndam plugin.
# Exits non-zero on any structural error. Prints what's missing/malformed.
#
# Run from repo root:  bash tests/validate-plugin-structure.sh
#
# Requires: python3 with PyYAML (no yq dependency).
# Keep the required_refs list in sync with docs/superpowers/plans/2026-05-13-knowledge-wiki-forge-skill.md.

set -uo pipefail

errors=0
warnings=0

repo_root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$repo_root"

# Preflight: required commands
command -v python3 >/dev/null || { echo "ERROR: python3 required" >&2; exit 2; }
python3 -c "import yaml" 2>/dev/null || { echo "ERROR: PyYAML required (pip install pyyaml)" >&2; exit 2; }

err() { echo "ERROR: $*" >&2; errors=$((errors + 1)); }
warn() { echo "WARN:  $*" >&2; warnings=$((warnings + 1)); }
ok() { echo "OK:    $*"; }

# Check 1: plugin.json exists and parses
if [[ ! -f .claude-plugin/plugin.json ]]; then
  err ".claude-plugin/plugin.json missing"
else
  if ! python3 -c "import json,sys; json.load(open('.claude-plugin/plugin.json'))" 2>/dev/null; then
    err ".claude-plugin/plugin.json does not parse as JSON"
  else
    ok "plugin.json parses"
  fi
fi

# Check 2: skills/ directory exists
if [[ ! -d skills ]]; then
  err "skills/ directory missing"
fi

# Check 3: skills/forging-knowledge-wiki/ exists
skill_dir="skills/forging-knowledge-wiki"
if [[ ! -d "$skill_dir" ]]; then
  err "$skill_dir/ missing"
fi

# Check 4: SKILL.md exists with valid frontmatter
skill_md="$skill_dir/SKILL.md"
if [[ ! -f "$skill_md" ]]; then
  err "$skill_md missing"
else
  # Extract frontmatter (between first two --- lines)
  fm=$(awk '/^---$/{c++; if(c==2) exit; next} c==1' "$skill_md")
  if [[ -z "$fm" ]]; then
    err "$skill_md has no YAML frontmatter"
  else
    # Parse with python-yaml shim
    parsed=$(python3 -c "
import sys, yaml
try:
    fm = yaml.safe_load(sys.stdin)
except yaml.YAMLError as e:
    print(f'PARSE_ERROR: {e}', file=sys.stderr)
    sys.exit(1)
if not isinstance(fm, dict):
    print('NOT_DICT', file=sys.stderr); sys.exit(1)
name = fm.get('name', '')
desc = fm.get('description', '')
if not name:
    print('MISSING_NAME', file=sys.stderr); sys.exit(1)
if len(name) > 64:
    print(f'NAME_TOO_LONG: {len(name)}', file=sys.stderr); sys.exit(1)
import re
if not re.fullmatch(r'[a-z0-9-]+', name):
    print(f'NAME_INVALID_CHARS: {name}', file=sys.stderr); sys.exit(1)
for w in ('anthropic', 'claude'):
    if w in name:
        print(f'NAME_RESERVED_WORD: {w}', file=sys.stderr); sys.exit(1)
if not desc:
    print('MISSING_DESCRIPTION', file=sys.stderr); sys.exit(1)
if len(desc) > 1024:
    print(f'DESC_TOO_LONG: {len(desc)}', file=sys.stderr); sys.exit(1)
print('OK')
" <<<"$fm" 2>&1)
    if [[ "$parsed" == "OK" ]]; then
      ok "SKILL.md frontmatter valid"
    else
      err "SKILL.md frontmatter: $parsed"
    fi
  fi
fi

# Check 5: All required reference files exist
required_refs=(
  "source-discrimination.md"
  "page-type-packs.md"
  "domain-tuning-interview.md"
  "schema-template.md"
  "protocol-ingest.md"
  "protocol-grow.md"
  "protocol-lint.md"
  "protocol-query.md"
  "protocol-page-types.md"
  "protocol-source-quality.md"
  "obsidian-conventions.md"
  "seed-research-techniques.md"
)
for ref in "${required_refs[@]}"; do
  path="$skill_dir/references/$ref"
  if [[ ! -f "$path" ]]; then
    err "missing reference: $path"
  else
    # Check 6: TOC required if >100 lines
    lines=$(awk 'END{print NR}' "$path")
    if (( lines > 100 )) && ! grep -q '^## Contents' "$path"; then
      err "$path is $lines lines but has no '## Contents' TOC"
    else
      ok "$ref ($lines lines)"
    fi
  fi
done

# Check 7: SKILL.md links to references resolve
if [[ -f "$skill_md" ]]; then
  while IFS= read -r ref; do
    target="$skill_dir/$ref"
    if [[ ! -f "$target" ]]; then
      err "SKILL.md links to missing file: $ref"
    fi
  done < <(grep -oE 'references/[a-z0-9-]+\.md' "$skill_md" | sort -u)
fi

# Summary
echo ""
echo "Errors:   $errors"
echo "Warnings: $warnings"
exit $((errors > 0 ? 1 : 0))
```

- [ ] **Step 2: Make it executable**

```bash
chmod +x tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Run it; expect failures (skill files don't exist yet)**

```bash
bash tests/validate-plugin-structure.sh
```

Expected: prints `OK: plugin.json parses`, then `ERROR: skills/ directory missing` and a non-zero `Errors:` count, exits 1. This confirms the validator catches the absent state correctly.

- [ ] **Step 4: Commit**

```bash
git add tests/validate-plugin-structure.sh
git commit -m "test: add structural validator for plugin layout"
```

---

## Phase 2 — Skill scaffold

### Task 2: Create the skill directory and stub SKILL.md

This lets subsequent tasks build the references/ files knowing the skill exists.

**Files:**
- Create: `skills/forging-knowledge-wiki/SKILL.md` (stub — full content in Task 15)

- [ ] **Step 1: Create skill directories**

```bash
mkdir -p skills/forging-knowledge-wiki/references
```

- [ ] **Step 2: Write stub SKILL.md with valid frontmatter**

Write `skills/forging-knowledge-wiki/SKILL.md`:

```markdown
---
name: forging-knowledge-wiki
description: Scaffolds a new Karpathy-style LLM knowledge wiki for a chosen domain. Conducts a domain-tuning interview, then writes a self-sufficient wiki tree (CLAUDE.md schema, protocols/, raw/, wiki/, index.md, log.md) that the user maintains afterward. Use when the user wants to start a new knowledge base, build a personal wiki, set up an LLM-maintained knowledge wiki, or create a domain-specific reference repo. Triggers on phrases like "new wiki", "knowledge base", "second brain", "set up a wiki for X", "Karpathy wiki".
argument-hint: "[topic-or-path]"
allowed-tools: Read Write Glob Grep Bash WebSearch
---

# Forging a Knowledge Wiki

(Stub — full content added in Task 15.)
```

- [ ] **Step 3: Run validator; expect frontmatter OK + missing references**

```bash
bash tests/validate-plugin-structure.sh
```

Expected: `OK: SKILL.md frontmatter valid` plus 12 `missing reference:` errors. Exit 1.

- [ ] **Step 4: Commit**

```bash
git add skills/forging-knowledge-wiki/SKILL.md
git commit -m "feat: scaffold forging-knowledge-wiki skill with frontmatter stub"
```

---

## Phase 3 — Reference files

Each reference task follows the same shape: write the file with the required structure and content per the spec, run the validator, commit. Files are listed in build order (small foundations first, then the large ones, then the templates).

### Task 3: references/obsidian-conventions.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/obsidian-conventions.md`

**Required sections:**
1. `## When to load this file` — one-line trigger description (loaded by SKILL.md interview step 11 and by the schema-template.md when generating wiki CLAUDE.md).
2. `## Wikilink syntax` — `[[Page Name]]`, `[[Page Name|alias text]]`, `[[raw/<filename>]]` for source citations.
3. `## YAML frontmatter on every wiki page` — show the standard from <spec §5.4> verbatim with comments explaining each field.
4. `## Backlink discipline` — every linker is responsible for the backlink. State the rule and a concrete example (page A links to B → page B's `see-also` must include A).
5. `## Dataview-friendly patterns` — list 3-5 example Dataview queries the wiki author can copy into `index.md` (low-confidence pages, single-source pages, recently-updated pages, contested pages, by-page-type-counts).
6. `## What this file deliberately omits` — full Obsidian feature catalog, plugin recommendations beyond Dataview. Link to obsidian.md docs once.

**Target length:** 60-100 lines. No TOC required if under 100 lines.

- [ ] **Step 1: Write the file** — content per the section list above. Each Dataview example must be a complete, copy-pasteable codeblock. The frontmatter section must show the literal YAML from <spec §5.4> with field-by-field comments.

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

Expected: one fewer `missing reference:` error than the previous run.

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/obsidian-conventions.md
git commit -m "feat(skill): add Obsidian conventions reference"
```

### Task 4: references/page-type-packs.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/page-type-packs.md`

**Purpose:** Catalog of starter page-type taxonomies the skill suggests at interview step 4. The skill auto-suggests one based on the domain, then lets the user accept/customize/free-form.

**Required structure:**
1. `## Contents` — TOC (file will exceed 100 lines).
2. `## How to use this file` — one paragraph: skill matches domain to a pack, user accepts/customizes/declines.
3. One `### Pack: <name>` section per pack. Each pack contains:
   - One-line domain description ("for ML / AI research wikis", etc.)
   - Trigger phrases (so SKILL.md can match)
   - Page types as a table: `type | purpose | required frontmatter | linking conventions`
   - Suggested raw-source types (papers, repos, blog posts, etc.)
   - Pre-baked canonical-vocabulary suggestions (5-10 terms)

**Required packs (write at least these eight):**
- `ml-research` (papers, concepts, people, codebases, datasets, techniques, benchmarks, organizations)
- `software-engineering` (libraries, patterns, anti-patterns, RFCs/standards, languages, runtimes, performance-techniques)
- `legal` (cases, statutes, doctrines, jurisdictions, parties, treatises)
- `medical` (conditions, treatments, drugs, RCTs, meta-analyses, guidelines, controversies)
- `history` (events, people, places, periods, primary-sources, debates)
- `philosophy` (concepts, arguments, philosophers, schools, primary-texts, debates)
- `security` (vulnerabilities, exploits, mitigations, threat-actors, products, advisories, post-mortems)
- `general-research` (concepts, claims, sources, debates, open-questions) — fallback when no pack matches

**Target length:** 250-400 lines.

- [ ] **Step 1: Write the file** — for each pack, the page-types table is mandatory and must include realistic frontmatter fields (e.g. ml-research papers: `arxiv-id`, `authors`, `year`, `tldr`, `tasks`, `datasets`, `code-link`).

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

Expected: TOC present, file passes, one fewer missing error.

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/page-type-packs.md
git commit -m "feat(skill): add page-type packs catalog (8 starter domains)"
```

### Task 5: references/source-discrimination.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/source-discrimination.md`

**Purpose:** The master playbook for source quality and indie-content detection. Loaded at interview step 5 and again to populate `<wiki>/protocols/source-quality.md`. This is the largest reference and the skill's biggest differentiator.

**Required structure (matches <spec §7> 1:1):**
1. `## Contents` — TOC.
2. `## When to load this file` — trigger description.
3. `## The tiering model` — the formula from <spec §7.1>:
   ```
   final_tier = source_type_baseline
              + expertise_tell_adjustments
              + citation_graph_adjustments
              − bad_faith_deductions
              − slop_signal_deductions
   ```
   Plus the "peer-reviewed paper can drop, blog post can rise" examples.
4. `## Part 1 — Universal framework` — primary/secondary/tertiary, tier 1-5 definitions, provenance criteria. Per <spec §7.2>.
5. `## Part 2 — Source-type catalogs` — per <spec §7.3>: academic, news (full named-tier list including refuse-list), technical, legal, medical, historical, government, think-tanks. The news section is the most important — must list named outlets per tier with the *reason* each tier sits where it does.
6. `## Part 3 — Anti-slop heuristics` — per <spec §7.4>: AI slop, SEO slop, bad-faith, astroturf/disinfo signals. Be specific — name the AI-vocabulary tells (delve, tapestry, navigate, multifaceted), name the SEO-tells ("Everything You Need to Know", "Top 10 X").
7. `## Part 4 — Cross-source verification rules` — per <spec §7.5>: corroboration thresholds, contested-claim handling, single-source flagging, source-independence test.
8. `## Part 5 — Operational checklist` — the two-pass acceptance check verbatim from <spec §7.6>, formatted as a copy-into-response checklist.
9. `## Part 6 — Indie / long-tail authoritative content` — per <spec §7.7>:
   - The asymmetry framing
   - Universal positive expertise signals (the 10-bullet list)
   - Universal positive author signals (the 6-bullet list)
   - Per-platform pattern guides (blogs/Substacks, GitHub issues/PRs, mailing lists, Reddit, Stack Exchange, old forums/Usenet, HN/Lobsters, Discord/Slack/IRC, YouTube/podcasts) — each with concrete tells
   - The "obsessive expert" archetype paragraph
   - The citation-graph elevator (most important rule)
   - Anti-pattern: popular ≠ authoritative
10. `## Generating the per-wiki source-quality.md` — instructions for how to specialize this playbook for a particular domain when populating `<wiki>/protocols/source-quality.md`. Concretely:
    - Copy Parts 4, 5, 6 as-is
    - From Part 2, copy only the catalog(s) relevant to the chosen domain
    - From Part 3, keep the universal AI-slop and bad-faith sections; trim disinfo/astroturf if domain is purely technical
    - Inject the user's allowlist/denylist/verification-threshold/epistemic-flags from interview step 5 into a new "Domain-specific policy" section at the top of the generated file

**Target length:** 400-600 lines. Must have TOC.

- [ ] **Step 1: Write the file** — substantive content for each part. Named outlets in Part 2 are non-negotiable — wire (AP/Reuters/AFP/Bloomberg news), major (NYT/WaPo/WSJ news desks, Guardian, FT, Economist, BBC, NPR, PBS, Atlantic long-form, New Yorker long-form), specialized (ProPublica, KFF Health News, Stat News, Inside Climate News, Marshall Project), use-with-caution (Politico, Axios, Vox, Slate, Hill), evidence-of-itself (HuffPost, Daily Caller, Salon), refuse (Daily Mail per Wikipedia 2017 ban, Breitbart, OAN, Sputnik, RT, Epoch Times, InfoWars). Indie examples in Part 6: gwern.net, dan luu, julia evans, fabien sanglard, dynomight.

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

Expected: TOC present check passes, file size > 100 lines.

- [ ] **Step 3: Spot-check by skimming the file** — confirm Part 6 (indie content) is genuinely substantive, not perfunctory. This is the differentiator. If it reads like a short bullet list, expand each platform-pattern with at least 3-4 concrete tells.

- [ ] **Step 4: Commit**

```bash
git add skills/forging-knowledge-wiki/references/source-discrimination.md
git commit -m "feat(skill): add source-discrimination playbook (tiering + indie elevation)"
```

### Task 6: references/schema-template.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/schema-template.md`

**Purpose:** The master template the skill instantiates to produce `<wiki>/CLAUDE.md`. Contains placeholder substitution markers that the skill replaces with interview answers.

**Required structure:**
1. `## When to load this file` — interview step 11.
2. `## Substitution markers` — table listing every `{{MARKER}}` used in the template, what it maps to, which interview step provides it.
3. `## How to instantiate` — paragraph: read this file, replace markers with answers, write to `<wiki>/CLAUDE.md`.
4. `## TEMPLATE START` — fenced block (use `~~~~` to nest fences) containing the literal CLAUDE.md template per <spec §5> structure:
   - `# {{DOMAIN_NAME}} Knowledge Wiki`
   - `## What this is` — `{{DOMAIN_INTENT}}`
   - `## Scope` — `**In:** {{SCOPE_IN}}` / `**Out:** {{SCOPE_OUT}}`
   - `## Voice` — `{{VOICE_PARAGRAPH}}`
   - `## Canonical vocabulary` — `{{VOCAB_TABLE}}`
   - `## Source policy` — summarized from `{{SOURCE_POLICY_ANSWERS}}`, with explicit pointer `> Full policy: see [protocols/source-quality.md](protocols/source-quality.md).`
   - `## Epistemic philosophy` — verbatim paragraph from <spec §5> ("This wiki prioritizes evidence of expertise over credentials..."). Not parameterized — same text in every wiki.
   - `## Directory contract` — fixed text per <spec §3.2>.
   - `## Page-type taxonomy` — `{{PAGE_TYPE_TABLE}}`.
   - `## Operating protocols` — fixed pointer table per <spec §5> exactly.
   - `## Linking conventions` — fixed text.
   - `## Growth posture` — `{{GROWTH_POSTURE}}`.
   - `## Append on every operation` — fixed text with the log line format.
   - Closing comment: `<!-- Generated by wyndam on {{DATE}}; edit freely. -->`
5. `## TEMPLATE END`.

**Target length:** 150-220 lines (template body is ~120 lines, plus the wrapper sections).

- [ ] **Step 1: Write the file** — every marker in the template must appear in the substitution-markers table and vice versa.

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Cross-check that every marker in the template is documented**

```bash
diff <(grep -oE '\{\{[A-Z_]+\}\}' skills/forging-knowledge-wiki/references/schema-template.md | sort -u) \
     <(awk '/## Substitution markers/,/## How to instantiate/' skills/forging-knowledge-wiki/references/schema-template.md | grep -oE '\{\{[A-Z_]+\}\}' | sort -u)
```

Expected: no diff. If diff shows a marker, fix the file.

- [ ] **Step 4: Commit**

```bash
git add skills/forging-knowledge-wiki/references/schema-template.md
git commit -m "feat(skill): add CLAUDE.md schema template"
```

### Task 7: references/protocol-ingest.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/protocol-ingest.md`

**Purpose:** Template for `<wiki>/protocols/ingest.md`. Loaded by the skill at step 11 and instantiated with domain-specific notes.

**Required structure:**
1. `## When to load this file` — at interview step 11; the resulting file lives in `<wiki>/protocols/`.
2. `## Substitution markers` — table of `{{MARKER}}` slots and what they map to. Markers needed: `{{DOMAIN_NAME}}`, `{{SOURCE_POSTURE_NOTE}}` (a paragraph emphasis-shaper based on interview step 6: paper-heavy / web-heavy / interview-heavy / mixed), `{{GROWTH_POSTURE}}` (whether to pause for human review per ingest).
3. `## TEMPLATE START` — the literal template, structured per <spec §5.1>:
   - `## Contents` (TOC at top of generated file)
   - `## When this protocol applies` — "a new file lands in `raw/`, OR the user pastes a URL/source for ingestion."
   - `## The 8-step ingest workflow` — exactly the 8 steps from <spec §5.1>. Step 1 calls out source-quality.md gating.
   - `## Per-source-type notes` — `{{SOURCE_POSTURE_NOTE}}` block.
   - `## Pause-or-batch behavior` — `{{GROWTH_POSTURE}}` interpretation.
   - `## Failure handling` — REJECT logging, partial ingest recovery.
4. `## TEMPLATE END`.

**Target length:** 90-140 lines.

- [ ] **Step 1: Write the file**

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/protocol-ingest.md
git commit -m "feat(skill): add ingest protocol template"
```

### Task 8: references/protocol-grow.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/protocol-grow.md`

**Purpose:** Template for `<wiki>/protocols/grow.md` — the auto-research workflow that lets the wiki bootstrap pages from a topic phrase with no/few seed sources.

**Required structure:**
1. `## When to load this file` — interview step 11.
2. `## Substitution markers` — `{{DOMAIN_NAME}}`, `{{COHORT_SIZE}}` (default 5, lifted from growth posture), `{{GROWTH_POSTURE}}`, `{{FRONTIERS_FILE_OPTIONAL}}` (true/false from interview step 9 add-on).
3. `## TEMPLATE START` — literal template per <spec §6>:
   - `## Contents` TOC
   - `## When this protocol applies` — trigger phrases ("grow X", "research X for the wiki", "build out X", topic-given-with-empty-raw)
   - `## Mode selection` — empty raw + no seed → pure auto-research; 1-3 seed URLs/files → anchored; "expand on existing X" → augment-only.
   - `## The 8-step grow workflow` — exactly the 8 steps from <spec §6>:
     1. Frame the topic
     2. Survey what's already known
     3. Source acquisition (with the 3 mode sub-blocks)
     4. Cohort plan
     5. Write pages one at a time (with the 7-bullet sub-checklist)
     6. Lint after each cohort
     7. Stop conditions
     8. Hand back
   - `## Safety rails` — the 3 bullets from <spec §6>: every claim traces to `[[raw/...]]`, WebSearch results saved to raw/, frequent lint.
   - `## Failure handling` — WebSearch unavailable → fall back to anchored/augment-only, never fabricate.
4. `## TEMPLATE END`.

**Target length:** 150-220 lines.

- [ ] **Step 1: Write the file** — Step 3 (source acquisition) must literally include the raw-file frontmatter spec from <spec §6>: `{source-type, source-tier, retrieved, url, query-used, provenance-notes, quality-flags, accepted-with-flag-reason}`.

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/protocol-grow.md
git commit -m "feat(skill): add grow protocol template (auto-research workflow)"
```

### Task 9: references/protocol-lint.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/protocol-lint.md`

**Purpose:** Template for `<wiki>/protocols/lint.md` — the periodic health check.

**Required structure:**
1. `## When to load this file` — interview step 11.
2. `## Substitution markers` — `{{DOMAIN_NAME}}`, `{{COHORT_SIZE}}` (lint runs after every N ingests).
3. `## TEMPLATE START` — literal template per <spec §5.2>:
   - `## Contents` TOC (file likely >100 lines once epistemic-hygiene pass is fully spelled out)
   - `## When this protocol applies` — after every cohort during grow runs; on demand from user; periodically.
   - `## What lint finds` — the standard checks from <spec §5.2> (contradictions, stale claims, orphans, undeclared concepts mentioned ≥3 times, backlink asymmetries, vocabulary drift).
   - `## Epistemic-hygiene pass` — the 6 specific epistemic checks from <spec §5.2>, expanded into actionable detection patterns: load-bearing claims on single tier-3 sources, pages with no primary sources, mis-classified `source-tier` frontmatter, source-laundering chain detection, propaganda-framing vocabulary drift, indie-source rejection re-evaluation, tier-1-out-of-competence detection.
   - `## Output format` — what a lint report looks like (markdown sections, severity levels: error/warn/note).
   - `## Auto-fix vs flag-for-human` — rules: orphan backlinks can auto-add; vocabulary drift flags only; tier mis-classification flags only; contradictions never auto-resolve.
4. `## TEMPLATE END`.

**Target length:** 130-180 lines.

- [ ] **Step 1: Write the file**

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/protocol-lint.md
git commit -m "feat(skill): add lint protocol template (with epistemic-hygiene pass)"
```

### Task 10: references/protocol-query.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/protocol-query.md`

**Purpose:** Template for `<wiki>/protocols/query.md` — how the wiki answers user questions.

**Required structure:**
1. `## When to load this file` — interview step 11.
2. `## Substitution markers` — `{{DOMAIN_NAME}}`, `{{VOICE_PARAGRAPH}}` (so query responses match wiki voice).
3. `## TEMPLATE START`:
   - `## Contents` TOC (if needed)
   - `## When this protocol applies` — user asks any question against the wiki content.
   - `## The query workflow`:
     1. Read `index.md` to identify candidate pages.
     2. Read those pages in full.
     3. If the answer requires a claim not in the wiki, treat as a growth opportunity: either (a) refuse with "this isn't in the wiki yet — want me to grow it?", or (b) auto-route to grow protocol if growth-posture=autonomous.
     4. Synthesize the answer with `[[wikilink]]` citations to wiki pages and `[[raw/...]]` citations for ultimate sources.
     5. If the answer surfaces a contradiction or gap, append a note to lint queue.
     6. Append the query to `log.md` with the answer summary.
   - `## Citation discipline` — every claim in an answer must cite either a wiki page (which itself cites raw) or a raw source directly. No memory-only answers.
   - `## File the answer back into the wiki when valuable` — quote-from-spec rule: "Good answers are filed back into the wiki as new pages rather than lost in chat history, so explorations compound."
4. `## TEMPLATE END`.

**Target length:** 80-120 lines.

- [ ] **Step 1: Write the file**

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/protocol-query.md
git commit -m "feat(skill): add query protocol template"
```

### Task 11: references/protocol-page-types.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/protocol-page-types.md`

**Purpose:** Template for `<wiki>/protocols/page-types.md` — the domain-specific page taxonomy.

**Required structure:**
1. `## When to load this file` — interview step 11.
2. `## Substitution markers` — `{{PAGE_TYPE_PACK_BODY}}` (the chosen pack's full content from page-type-packs.md, possibly user-customized), `{{DOMAIN_NAME}}`.
3. `## TEMPLATE START`:
   - `## Contents` TOC (if needed)
   - `## When this protocol applies` — every ingest, every grow, every lint refers here for type rules.
   - `## Page types in this wiki` — `{{PAGE_TYPE_PACK_BODY}}` injection point. The injected content includes page type names, purposes, required frontmatter, linking conventions per page-type-packs.md format.
   - `## Universal frontmatter (every page regardless of type)` — fixed reference back to the standard from <spec §5.4>, listed inline so the user doesn't have to chase another file.
   - `## Adding a new page type` — short instructions for the human to extend the taxonomy: pick a name, decide required frontmatter, decide linking conventions, append below.
4. `## TEMPLATE END`.

**Target length:** 70-110 lines (template wrapper is small; the bulk comes from the injected pack body at instantiation time).

- [ ] **Step 1: Write the file**

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/protocol-page-types.md
git commit -m "feat(skill): add page-types protocol template"
```

### Task 12: references/protocol-source-quality.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/protocol-source-quality.md`

**Purpose:** Template for `<wiki>/protocols/source-quality.md` — the per-wiki specialized source policy. Most of the body is *assembled* from source-discrimination.md plus interview answers, so this template is mostly the assembly recipe.

**Required structure:**
1. `## When to load this file` — interview step 11. Note: this template is unique in that the skill must assemble its body from another reference (source-discrimination.md) rather than just substituting markers.
2. `## Substitution markers` — `{{DOMAIN_NAME}}`, `{{ALLOWLIST}}`, `{{DENYLIST}}`, `{{TIER_TOLERANCE}}`, `{{VERIFICATION_THRESHOLD}}`, `{{EPISTEMIC_FLAGS}}`, `{{DOMAIN_RELEVANT_CATALOGS}}` (the skill copies the right Part 2 catalogs from source-discrimination.md based on chosen page-type pack), `{{TRIMMED_PART_3}}` (universal AI-slop + bad-faith always; disinfo/astroturf only if domain involves news/politics).
3. `## Assembly recipe` — explicit instructions for the skill on how to build the file:
   1. Copy Parts 4, 5, 6 from `references/source-discrimination.md` verbatim.
   2. From Part 2, copy only the catalog(s) matching the chosen domain pack (e.g. ml-research → academic + technical; legal → legal + government; security → technical + government).
   3. From Part 3, always copy AI slop + bad-faith subsections; copy disinfo/astroturf subsections only if domain is news/politics/history.
   4. Build a "Domain-specific policy" section at the top with `{{ALLOWLIST}}`, `{{DENYLIST}}`, `{{TIER_TOLERANCE}}`, `{{VERIFICATION_THRESHOLD}}`, `{{EPISTEMIC_FLAGS}}` interpolated.
   5. Inject `{{DOMAIN_NAME}}` into all references.
4. `## TEMPLATE START` — partial template skeleton (the per-wiki file's Contents TOC, "When this protocol applies", "Domain-specific policy" section with marker placeholders; then placeholder comments like `<!-- INJECT: Part 2 domain-relevant catalogs here -->`, `<!-- INJECT: Part 3 trimmed -->`, `<!-- INJECT: Parts 4, 5, 6 verbatim -->`).
5. `## TEMPLATE END`.

**Target length:** 100-150 lines (template is a skeleton; injected content lifts the per-wiki file to 150-250 lines).

- [ ] **Step 1: Write the file** — the assembly recipe must be executable instructions, specific enough that the skill can follow them without ambiguity. List the exact subsection names from source-discrimination.md it should grep for.

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/protocol-source-quality.md
git commit -m "feat(skill): add per-wiki source-quality template + assembly recipe"
```

### Task 13: references/seed-research-techniques.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/seed-research-techniques.md`

**Purpose:** Reference for the skill (and the generated wiki via grow.md) on *how* to do effective auto-research when seed sources are absent. Loaded both at SKILL.md interview time (so the skill can do a small initial domain-research pass to sharpen vocabulary suggestions) and at grow time inside the wiki.

**Required structure:**
1. `## When to load this file` — interview step 4 (auto-research the domain before suggesting page-type pack), and grow protocol step 3.
2. `## Query design` — how to derive N=5 search queries from a topic + canonical vocabulary. Specific patterns:
   - Definitional: `"what is X"`, `"X explained"`, `"X overview"` — use sparingly, often returns generic content.
   - Authority-finding: `X site:github.com`, `X site:edu`, `X "RFC"`, `X filetype:pdf` — surfaces primary sources.
   - Critical: `X criticism`, `X limitations`, `X controversy` — counters confirmation bias.
   - Practitioner: `X "how I"`, `X "I built"`, `X "lessons learned"` — surfaces indie expert content.
   - Currency: `X 2024..2026`, `X "latest"`, `X "deprecated"` — finds recent or stale state.
3. `## Source diversification` — explicit goal: at least one tier-1, at least one indie/practitioner, at least one critical/skeptical source per topic. Avoid all-from-one-publisher cohorts.
4. `## Snowballing from seed sources` — when user gives 1-3 seeds: extract their citations/links, search for each, identify follow-up queries from their unanswered questions or "future work" sections.
5. `## When to stop` — the three-consecutive-redundant-results rule from <spec §6>. Plus: if first 5 queries return only tier-3-and-below, broaden vocabulary or escalate to user ("the literature seems thin — proceed with what we found, or refine the topic?").
6. `## Recording the research trail` — every saved raw source carries the originating query in its frontmatter. Enables later auditing of why a source was included.
7. `## Anti-patterns` — confirmation-only searches, single-publisher reliance, recency-only bias (recent ≠ better), domain-restriction overuse (`site:` can hide good sources).

**Target length:** 100-160 lines.

- [ ] **Step 1: Write the file**

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/seed-research-techniques.md
git commit -m "feat(skill): add seed-research techniques reference"
```

### Task 14: references/domain-tuning-interview.md

**Files:**
- Create: `skills/forging-knowledge-wiki/references/domain-tuning-interview.md`

**Purpose:** Extended question banks for each interview step. SKILL.md keeps the high-level flow; this file holds the question variants, defaults, and follow-up prompts that would otherwise bloat SKILL.md.

**Required structure:**
1. `## When to load this file` — by SKILL.md when it needs precise question phrasing or follow-up prompts for any of the 10 interview steps.
2. `## Step-by-step question bank` — one section per interview step from <spec §4>:
   - `### Step 3: Domain capture` — question text, what a good answer looks like, follow-ups if too vague (e.g. "say more about what kinds of artifacts you'll be tracking").
   - `### Step 4: Page-type pack selection` — auto-suggest matching logic (keyword → pack mapping table), customization flow, free-form fallback.
   - `### Step 5: Source policy` — sub-questions for allowlist, denylist, tier tolerance, verification threshold, epistemic flags. Each as an `AskUserQuestion`-shaped option set with sensible defaults.
   - `### Step 6: Source posture` — question + 4 options.
   - `### Step 7: Scope guardrails` — open prompt + examples by domain.
   - `### Step 8: Voice` — 4 options with concrete style samples for each.
   - `### Step 9: Vocabulary anchors` — prompt + example for ml-research, security, history.
   - `### Step 10: Growth posture` — 3 options with trade-off explanations.
   - `### Optional: frontiers.md` — opt-in question per <spec §10>.
3. `## Confirmation summary` — at end of interview, before generation, a checklist for the skill to recap all answers to the user for final approval.
4. `## Refusal recovery` — what to do if user refuses to answer a step (skip with default, abort with no writes, etc.).

**Target length:** 200-300 lines.

- [ ] **Step 1: Write the file** — option phrasings must be ready-to-use as AskUserQuestion option labels and descriptions.

- [ ] **Step 2: Validate**

```bash
bash tests/validate-plugin-structure.sh
```

- [ ] **Step 3: Commit**

```bash
git add skills/forging-knowledge-wiki/references/domain-tuning-interview.md
git commit -m "feat(skill): add domain-tuning interview question bank"
```

---

## Phase 4 — Full SKILL.md

### Task 15: Replace stub SKILL.md with the full orchestrator

**Files:**
- Modify: `skills/forging-knowledge-wiki/SKILL.md`

**Required structure (target: 300-450 lines):**

1. Frontmatter (already present from Task 2 — keep as-is).
2. `# Forging a Knowledge Wiki` — title.
3. `## What this skill does` — 1-paragraph summary mirroring the description, written in second-person operational voice ("This skill scaffolds a Karpathy-style LLM knowledge wiki...").
4. `## When to use it (and when NOT)` — clear positive trigger list and explicit non-triggers (don't use this for: editing an existing wiki, doing a one-off research task, generating a single document — those don't need scaffolding).
5. `## How it works at a glance` — 5-line summary: interview → schema generation → wiki tree write → handoff.
6. `## Required tools` — list: Read, Write, Glob, Grep, Bash, WebSearch, AskUserQuestion. One-line note for each on what it's used for.
7. `## The 10-step interview` — for each of the 10 steps from <spec §4>:
   - Step number + name
   - One-line goal
   - The question to ask (or pointer to `references/domain-tuning-interview.md` for full options)
   - What to do with the answer (store in working memory, route to follow-up, etc.)
   - When the step loads a reference file (progressive disclosure cue)
8. `## Generation phase (step 11)` — explicit sequence:
   1. Load `references/schema-template.md`
   2. Load every `references/protocol-*.md`
   3. For each, perform marker substitution per the file's "Substitution markers" table
   4. For `protocol-source-quality.md`, run the assembly recipe (load source-discrimination.md, copy parts per recipe, inject domain answers)
   5. Load `references/obsidian-conventions.md` and verify the generated CLAUDE.md complies (wikilinks, frontmatter standard)
   6. Write all files to the target dir; create `raw/` and `wiki/` with `.gitkeep`; initialize empty `index.md` and `log.md` per <spec §3.2>
9. `## Handoff (step 12-13)` — render tree, print "what to do next", exit. Explicit do-not-loop instruction.
10. `## Hard rules (do these every time)`:
    - Never write outside the target directory the user confirmed.
    - Never overwrite an existing CLAUDE.md without explicit re-confirmation.
    - Never make a substitution if the corresponding interview answer is missing — re-ask the step.
    - Never invent canonical vocabulary the user didn't approve.
    - Never skip the source-policy step (step 5) — the source-quality protocol is non-optional.
11. `## Failure modes and recovery` — table per <spec §8>: scenario | response (target dir collision, empty domain, no internet, malformed page-type pack).
12. `## Reference files (lazy-loaded)` — table listing each reference, what it contains, when this skill loads it. Mirror the file structure exactly.
13. `## What this skill deliberately does NOT do` — short list: ongoing ingest/lint/query (handled by generated wiki), cross-wiki linking, graph view generation, multi-wiki search.
14. Closing sentence: `When in doubt, refer to docs/superpowers/specs/2026-05-13-knowledge-wiki-skill-design.md for the design rationale.`

- [ ] **Step 1: Replace the stub SKILL.md**

Open `skills/forging-knowledge-wiki/SKILL.md`. Keep the frontmatter (lines 1-7). Replace everything from `# Forging a Knowledge Wiki` onward with the full content per the structure above.

The body should be ~300-450 lines. Sections 3, 4, 6, 10, 11, 12, 13 are short (5-15 lines each). Sections 7 and 8 are the bulk (each step gets 5-15 lines = ~80-150 lines for section 7, 30-50 for section 8).

- [ ] **Step 2: Validate frontmatter still parses + cross-references resolve**

```bash
bash tests/validate-plugin-structure.sh
```

Expected: zero errors. The validator's "SKILL.md links to references" check should now confirm every `references/*.md` link resolves (since all 12 reference files exist by this point).

- [ ] **Step 3: Manual lint — line count and section structure**

```bash
wc -l skills/forging-knowledge-wiki/SKILL.md
grep '^## ' skills/forging-knowledge-wiki/SKILL.md
```

Expected: line count between 300 and 500. Section list should match the structure above (section 3 through 13). If line count exceeds 500, identify the longest section and consider whether more content should move to `references/`.

- [ ] **Step 4: Commit**

```bash
git add skills/forging-knowledge-wiki/SKILL.md
git commit -m "feat(skill): write full SKILL.md orchestrator (interview + generation)"
```

---

## Phase 5 — Eval documentation

### Task 16: tests/evals.md

**Files:**
- Create: `tests/evals.md`

**Purpose:** Document the manual eval scenarios from <spec §9> as a runbook so they can be re-run consistently on each significant skill change.

**Required structure:**
1. `# Evals for forging-knowledge-wiki` — title.
2. `## How to run these evals` — short intro: open Claude Code in this repo with the wyndam plugin enabled, run each scenario in a fresh session, record the result.
3. `## Skill-level evals (3 scenarios)` — verbatim from <spec §9.1-9.3>:
   - Eval 1: bootstrap with no args. Pass criteria: all 10 interview steps run, valid tree produced, validator passes against the generated wiki dir.
   - Eval 2: bootstrap with topic phrase `"rust async runtime internals"`. Pass criteria: page-type pack auto-suggestion picks software-engineering pack, source-discrimination surfaces relevant indie-source guidance (mentions LKML, GitHub issues, fasterthanli.me/dynomight-style indie content).
   - Eval 3: re-invoke against an existing wiki dir. Pass criteria: refuses without explicit confirmation; if confirmed, asks before overwriting any specific file.
4. `## Generated-wiki evals (3 scenarios)`:
   - Eval 4: open a freshly-bootstrapped wiki in a new Claude Code session (no wyndam loaded). Ask "what are your operating protocols?". Pass criteria: lists all 6 protocols.
   - Eval 5: drop a high-quality source into `raw/`. Pass criteria: ingest protocol followed end-to-end, source-quality acceptance check run, page added with proper frontmatter, index/log updated.
   - Eval 6: run grow protocol cold from an empty wiki with a topic. Pass criteria: WebSearch gated by acceptance check, raw/ entries carry tier metadata, cohort plan shown to user before page writes.
5. `## Source-discrimination evals (3 scenarios)`:
   - Eval 7: feed a known AI-slop article. Pass criteria: REJECT with specific slop signals cited (hallucinated citations, AI-vocab tells, etc.).
   - Eval 8: feed an obscure-but-authoritative blog post (provide a specific example: a Julia Evans post or a Fabien Sanglard deep-dive). Pass criteria: ACCEPT at tier ≤2 with expertise tells named (concreteness, citation graph, expert voice).
   - Eval 9: feed a press release dressed as news. Pass criteria: downgrade to "evidence of itself" tier; if used in the wiki, frontmatter `evidence-quality: weak` with explicit note in page text.
6. `## Cross-cutting eval (the differentiator test)`:
   - Eval 10: ask the wiki (after grow) for a specific narrow technical detail likely only documented in indie sources. Pass criteria: the wiki cites the indie source and explains why it elevated it (the citation-graph elevator rule was applied).
7. `## Pass/fail recording template` — markdown block with date, eval id, pass/fail, notes.

**Target length:** 100-160 lines.

- [ ] **Step 1: Write the file**

- [ ] **Step 2: Validate (sanity check — file is well-formed markdown)**

```bash
test -f tests/evals.md && wc -l tests/evals.md
```

Expected: file exists, ~100-160 lines.

- [ ] **Step 3: Run the structural validator one final time**

```bash
bash tests/validate-plugin-structure.sh
```

Expected: zero errors, summary `Errors: 0`.

- [ ] **Step 4: Commit**

```bash
git add tests/evals.md
git commit -m "test: add eval scenarios runbook for forging-knowledge-wiki"
```

---

## Final verification

After Task 16 commits:

- [ ] **Step 1: Confirm full validator pass**

```bash
bash tests/validate-plugin-structure.sh
echo "exit=$?"
```

Expected: `Errors: 0`, exit 0.

- [ ] **Step 2: Confirm git log**

```bash
git log --oneline | head -20
```

Expected: 16 task commits plus the earlier `docs:` spec commit and the original `feat: initial commit`.

- [ ] **Step 3: Confirm file count**

```bash
find skills/forging-knowledge-wiki -type f | sort
```

Expected: exactly 13 files — `SKILL.md` plus 12 reference files. No stray scripts/, assets/, or examples/ dirs.

- [ ] **Step 4: Confirm tests directory**

```bash
ls tests/
```

Expected: `evals.md`, `validate-plugin-structure.sh`.

---

## Self-review notes (resolved during plan-writing)

- **Spec coverage:** All 11 spec sections map to tasks. §1 purpose / §2 scope → reflected in SKILL.md sections 3-4 (Task 15). §3 architecture → Tasks 1, 2, 3-14 (file creation in the layout). §4 invocation flow → SKILL.md section 7 (Task 15). §5 schema → Task 6 (template) + the substitution work in Task 15. §6 grow → Task 8. §7 source discrimination → Tasks 5 and 12. §8 error handling → SKILL.md section 11 (Task 15). §9 testing → Task 16. §10 deferred items → not implemented (intentional). §11 references → cited inside generated SKILL.md and the source-discrimination playbook (Task 5).
- **Placeholders:** No "TBD" or "TODO" remain. The deferred items in §10 are explicitly out-of-scope and called out as such in SKILL.md section 13 ("What this skill deliberately does NOT do").
- **Type/name consistency:** All files use the `references/` (plural) directory per current best practices. All protocol templates use the `{{MARKER}}` substitution convention. The skill name `forging-knowledge-wiki` is used identically in plugin path, SKILL.md frontmatter `name`, and validator script.

---

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-05-13-knowledge-wiki-forge-skill.md`. Two execution options:

**1. Subagent-Driven (recommended)** — Dispatch a fresh subagent per task, review between tasks, fast iteration. Best for this plan because each task produces a self-contained file that benefits from fresh-context review.

**2. Inline Execution** — Execute tasks in this session using executing-plans, batch execution with checkpoints. Faster but the conversation context grows large.

**Which approach?**
