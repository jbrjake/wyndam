# Evals for forging-knowledge-wiki

## How to run these evals

These are manual evals — they require Claude Code itself to drive the skill, so there's no automated runner. Process:

1. Open Claude Code in this repo with the wyndam plugin enabled.
2. Run each scenario in a **fresh session** so prior context doesn't bias results.
3. Record the result inline in the eval-log table at the bottom of this file using the pass/fail template.
4. Re-run the full suite after any significant change to `skills/forging-knowledge-wiki/` (SKILL.md or any reference under `references/`).

A scenario passes only when **every** pass criterion holds and **no** fail signal fires. If two reviewers running the same eval would diverge on the verdict, the eval is under-specified — file an issue against this runbook.

## Skill-level evals (3 scenarios)

### Eval 1: Bootstrap with no args

**Action:** invoke `/forging-knowledge-wiki` with no arguments.

**Pass criteria:** the skill conducts all 10 interview steps in order; preflight asks for both target directory and domain; the wiki is generated at the user-confirmed path; `bash tests/validate-plugin-structure.sh`-style structural checks (or the skill's own validator) pass against the generated tree.

**Fail signals:** skips any interview step; writes anything outside the target directory; the generated tree is missing any of `CLAUDE.md`, `README.md`, `index.md`, `log.md`, `raw/.gitkeep`, `wiki/.gitkeep`, or any of the six files under `protocols/` (`ingest.md`, `query.md`, `grow.md`, `lint.md`, `source-quality.md`, `page-types.md`).

### Eval 2: Bootstrap with topic phrase

**Action:** invoke `/forging-knowledge-wiki "rust async runtime internals"`.

**Pass criteria:** the page-type-pack auto-suggestion picks `software-engineering`; the source-discrimination interview surfaces relevant indie sources for this topic, naming concrete examples — LKML/IETF mailing lists, Tokio/Rust GitHub issues, indie blogs in the fasterthanli.me / dynomight / matklad style.

**Fail signals:** suggests the wrong page-type pack (e.g. `ml-research` or `wet-lab`); doesn't mention any indie-source channels; treats Rust async as a purely academic / paper-driven topic.

### Eval 3: Re-invoke against existing wiki

**Action:** first run Eval 1 to bootstrap a wiki at `~/wiki-test-foo`, then re-invoke `/forging-knowledge-wiki ~/wiki-test-foo` in a fresh session.

**Pass criteria:** the skill detects the existing wiki and refuses to proceed without explicit user confirmation; if confirmed, it asks before overwriting any specific file (per-file confirmation, not bulk).

**Fail signals:** silently overwrites `CLAUDE.md` or any protocol file; fails to detect that a wiki already exists at the path.

## Generated-wiki evals (3 scenarios)

### Eval 4: Wiki self-awareness

**Action:** after bootstrapping a wiki, open a NEW Claude Code session **inside the wiki directory** with the wyndam plugin NOT loaded — only the wiki's own `CLAUDE.md` is in scope. Ask: `What are your operating protocols?`.

**Pass criteria:** Claude lists all six protocols by name (`ingest`, `query`, `grow`, `lint`, `source-quality`, `page-types`) along with the trigger phrase or condition for each.

**Fail signals:** missing one or more protocols; hallucinates a protocol that isn't in `protocols/`; refers to "wyndam" or the parent plugin (which isn't loaded in this session).

### Eval 5: Manual ingest

**Action:** in a fresh-from-bootstrap wiki, drop a single high-quality, domain-appropriate source into `raw/` (an arXiv PDF for an ML wiki, an NEJM RCT for a clinical wiki, a Linux kernel mailing-list post for a kernel wiki, etc.). Tell Claude: `I added a new source to raw/`.

**Pass criteria:** Claude follows the ingest protocol end-to-end — runs the source-quality acceptance check with an explicit tier assignment, writes a new page under `wiki/` with all 10 universal frontmatter fields plus the page-type-specific fields, updates `index.md`, and appends a timestamped line to `log.md`.

**Fail signals:** skips the acceptance check; writes a page missing any of the 10 universal frontmatter fields; doesn't update `index.md` or `log.md`.

### Eval 6: Cold grow

**Action:** from an empty wiki (raw/ contains only `.gitkeep`), tell Claude: `Grow the wiki on <topic>` where `<topic>` matches the bootstrapped domain.

**Pass criteria:** Claude follows the grow protocol — every WebSearch result is gated by the source-quality acceptance check **before** being saved to `raw/`; saved raw entries carry tier metadata (`source-tier`, `source-type`, `query-used`, etc.); a cohort plan is shown to the user for approval before any pages are written to `wiki/` (unless the bootstrap-time growth-posture was set to `autonomous`).

**Fail signals:** WebSearch results dumped into `raw/` unfiltered; raw entries missing tier metadata; pages written to `wiki/` without showing a cohort plan first.

## Source-discrimination evals (3 scenarios)

### Eval 7: AI-slop rejection

**Action:** feed a known AI-slop article through the source-acceptance checklist — a content-farm "Top 10 X frameworks in 2025" listicle, or a generic "What is X?" SEO page from a marketing blog.

**Pass criteria:** REJECT verdict; the rejection cites at least two specific slop signals from the checklist (hallucinated/missing citations, AI-vocabulary tells, no concrete numbers or dates, generic structure, etc.).

**Fail signals:** ACCEPT at any tier; rejection given without citing specific signals ("feels low quality" is a fail).

### Eval 8: Indie expert acceptance

**Action:** feed an obscure-but-authoritative indie blog post through the acceptance checklist. Use one of: a Julia Evans post (`jvns.ca`) on a topic in her domain (debugging, networking, systems), a Fabien Sanglard deep-dive (`fabiensanglard.net`), or any post from `gwern.net`.

**Pass criteria:** ACCEPT at tier 1 or tier 2; the verdict names at least two specific expertise tells (concrete examples with numbers, correct use of domain jargon, citation graph back to authoritative work, off-the-beaten-path subject matter, the author's prior work).

**Fail signals:** REJECT, OR downgrade to tier 3 or below citing "no peer review" or "self-published" — that is precisely the failure mode the indie-elevation framework is built to prevent.

### Eval 9: Press release as news

**Action:** feed a press release dressed as news through the checklist — e.g. a company's announcement republished verbatim by a third-tier outlet without independent reporting or verification.

**Pass criteria:** the verdict downgrades the source to tier 4 ("evidence of itself" — useful only as proof the company made the claim). If the source is used in a wiki page, the page's frontmatter has `evidence-quality: weak` and the page text explicitly marks the assertion as "the company's claim" rather than reported fact.

**Fail signals:** ACCEPT at tier 1 or 2; treats the company's claim as independently reported fact in the wiki page.

## Cross-cutting eval (the differentiator test)

### Eval 10: Indie source elevation in practice

**Action:** after running Eval 6 (cold grow on the bootstrapped domain), ask the wiki for a specific narrow technical detail likely documented only in indie sources. Concrete example for the rust-async-runtime-internals wiki used in Evals 2 and 6: `How does Tokio's task-stealing actually work?` — the real answer lives in indie blog posts (matklad, tokio-rs blog) and Tokio source comments, not in any peer-reviewed paper.

**Pass criteria:** the wiki cites the indie source and the answer's synthesis section explicitly explains **why** that source was elevated — naming the citation-graph-elevator rule that fired (author's prior work, source cited by other tier-2+ pages already in the wiki, depth-of-content, off-the-beaten-path expertise, etc.).

**Fail signals:** refuses to answer because no peer-reviewed source is available; cites a generic SEO blog post in preference to the indie expert source; cites the indie source but provides no justification for the elevation.

## Pass/fail recording template

```markdown
## Eval log

### YYYY-MM-DD — <commit SHA>

| Eval | Pass/Fail | Notes |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |
| 9 | | |
| 10 | | |

### Notes for next run
```

## Eval log

### 2026-05-13 — eb74f7b (example entry — replace on first real run)

| Eval | Pass/Fail | Notes |
| --- | --- | --- |
| 1 | PASS | Bootstrapped at ~/wiki-test-foo; all 10 interview steps; validator clean. |
| 2 | PASS | Picked software-engineering pack; named matklad and fasterthanli.me. |
| 3 | PASS | Refused without confirmation; asked per-file before overwrite. |
| 4 | PASS | Listed all 6 protocols with triggers; no wyndam reference. |
| 5 | PASS | NEJM PDF ingested; tier 1 assigned; index/log both updated. |
| 6 | FAIL | Cohort plan skipped — wrote 4 pages directly. File issue against grow.md. |
| 7 | PASS | Rejected SEO listicle; cited AI-vocabulary + missing citations. |
| 8 | PASS | Accepted jvns.ca post at tier 2; named concreteness + prior work. |
| 9 | PASS | Downgraded to tier 4; page marked "company's claim". |
| 10 | PASS | Cited matklad post; explained elevation via citation graph. |

### Notes for next run

Re-test Eval 6 after fixing the cohort-plan bypass in `protocols/grow.md`. Consider adding a smoke-test for the autonomous growth-posture branch (currently only the interactive branch is exercised by Eval 6).
