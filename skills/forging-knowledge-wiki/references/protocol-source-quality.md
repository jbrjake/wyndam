# Source-quality protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [Assembly recipe](#assembly-recipe)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md interview step 11 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/source-quality.md` and becomes the per-wiki source policy that ingest and grow consult on every new source. Unlike every other protocol template in this directory, the body here is not a mostly-finished document with a few `{{MARKER}}` substitutions: it is a SKELETON with explicit injection points (`<!-- INJECT: ... -->` HTML comments) where the skill must lift entire sections from `references/source-discrimination.md` and splice them in. The pack→catalog mapping the recipe uses is mirrored from `references/source-discrimination.md` section 10 ("Generating the per-wiki source-quality.md"); the two files must stay in sync, and section 10 of `source-discrimination.md` is the canonical source if they ever diverge.

## Substitution markers

The skill must replace every `{{...}}` marker below with the corresponding interview answer before writing the output. The `<!-- INJECT: ... -->` comments in the template body are NOT markers and are handled per the assembly recipe instead of by simple substitution.

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used in title and in every "this wiki / this domain" reference inside the injected sections. | 3 |
| `{{ALLOWLIST}}` | Explicit allowlist of preferred publishers, journals, blogs, and communities for this domain. | 5 |
| `{{DENYLIST}}` | Explicit denylist of banned outlets, mills, and known-bad publishers. | 5 |
| `{{TIER_TOLERANCE}}` | Acceptable source tiers for this domain (e.g., "T1-T3 default; T4 only with corroboration; T5 banned"). | 5 |
| `{{VERIFICATION_THRESHOLD}}` | Corroboration requirement for contested claims (e.g., "two independent T1-T2 sources"). | 5 |
| `{{EPISTEMIC_FLAGS}}` | Domain-specific flags (e.g., "in nutrition, treat industry-funded RCTs with extra scrutiny"; "in security, treat vendor whitepapers as marketing unless cross-checked"). | 5 |
| `{{DOMAIN_RELEVANT_CATALOGS}}` | Which Part 2 catalogs from `source-discrimination.md` to copy. Skill picks based on chosen page-type pack per assembly recipe step 2. | interview step 5 → assembly time |
| `{{TRIMMED_PART_3}}` | Universal AI-slop + bad-faith subsections always; disinfo/astroturf only if domain involves news/politics/history per assembly recipe step 3. | interview step 5 → assembly time |

## Assembly recipe

The skill assembles `<wiki>/protocols/source-quality.md` by executing these five steps in order. Steps 1-3 lift content from `references/source-discrimination.md` verbatim (no rewording — the master playbook is the canonical phrasing); steps 4-5 do the per-wiki specialization that justifies generating a separate file at all.

1. **Copy the tiering model section + Parts 1, 4, 5, 6 from `references/source-discrimination.md` verbatim.** Universal — every wiki uses them. Locate by literal section headers: `## The tiering model`, `## Part 1 — Universal framework`, `## Part 4 — Cross-source verification rules`, `## Part 5 — Operational checklist`, `## Part 6 — Indie / long-tail authoritative content`. Copy from each header through the line before the next `## ` (or EOF). Without Parts 1 + the tiering model, per-wiki references to "tier 1 / tier 2 / primary vs secondary" would be unanchored.

2. **From Part 2, copy ONLY the catalog(s) relevant to the chosen page-type pack.** The mapping (mirrored from `source-discrimination.md` section 10):

   - `ml-research` → academic + technical
   - `software-engineering` → technical
   - `legal` → legal + government
   - `medical` → medical
   - `history` → historical
   - `philosophy` → academic + historical
   - `security` → technical + government
   - `general-research` → all eight catalogs (fallback)

   Catalogs are sub-sections under `## Part 2 — Source-type catalogs` in `source-discrimination.md`, identified by `### ` headers like `### Academic / scientific`, `### News`, `### Technical / software`, `### Legal`, `### Medical`, `### Historical`, `### Government / policy`, `### Think tanks`. Copy each selected sub-section in full (header through last line before the next `### ` or `## ` header).

   News-catalog default rule: every domain might benefit from the news catalog if the wiki ingests news at all. Default — include the news catalog if the user's source posture (interview step 6) is `web-research-heavy` or `mixed`; skip it for `paper-heavy` or `interview-heavy` postures. When the user's domain spans multiple packs, copy the union of relevant catalogs; when in doubt about a borderline catalog, copy it.

3. **From Part 3, always copy the AI-slop and bad-faith subsections** (universally relevant to any domain that ingests web content). Copy the disinfo and astroturf subsections only if the domain involves news, politics, or contemporary history — i.e., the chosen page-type pack is one of: `history`, `general-research`, OR the user's epistemic flags (interview step 5) reference politics, propaganda, or disinfo explicitly. Skip disinfo/astroturf in pure technical wikis (e.g., a `software-engineering`-only wiki) where they are noise weight reducing the file's signal-to-length ratio.

4. **Build a "Domain-specific policy" section AT THE TOP of the generated file** (after the Contents TOC and the When-this-applies section, before any injected catalogs). Interpolate the five user-answer markers as a YAML block:

   ```yaml
   Allowlist: {{ALLOWLIST}}
   Denylist: {{DENYLIST}}
   Tier tolerance: {{TIER_TOLERANCE}}
   Verification threshold: {{VERIFICATION_THRESHOLD}}
   Epistemic flags: {{EPISTEMIC_FLAGS}}
   ```

   Follow the YAML with 1-2 sentences of plain-English summary derived from the answers (e.g., "This wiki defaults to T1-T3 academic and technical sources; T4 community content requires one corroborating T1-T2 cite; industry-funded studies are flagged in frontmatter."). The policy section is what makes a per-wiki file actually per-wiki — without it every wiki would have identical source-quality protocols.

5. **Inject `{{DOMAIN_NAME}}` into all references** in the assembled body that say "this wiki", "this domain", or `<domain>`. The generated file should read as native to the domain, not as a generic playbook with the domain name bolted onto the title.

After all five steps, regenerate the Contents TOC to reflect the actual injected sections (the placeholder note in the template body flags this requirement). The expected length of the assembled per-wiki file is 150-250 lines depending on the page-type pack and how many catalogs and slop subsections were injected — short enough that the wiki maintainer will read it, long enough to be self-contained for routine ingest decisions without consulting the master.

## TEMPLATE START

~~~~markdown
# Source-quality protocol — {{DOMAIN_NAME}}

## Contents

<!-- INJECT: regenerate TOC after assembly to reflect injected sections -->

- [When this protocol applies](#when-this-protocol-applies)
- [Domain-specific policy](#domain-specific-policy)
- [How to use this protocol](#how-to-use-this-protocol)

## When this protocol applies

Every ingest of a new source, and every grow run before saving WebSearch results to `raw/`. The acceptance check defined below is the gate; nothing reaches `raw/` without passing it (or being saved with an explicit ACCEPT-WITH-FLAG marker per the operational checklist).

## Domain-specific policy

The settings below are the per-wiki overrides on top of the universal framework injected from `references/source-discrimination.md`. They were collected at interview step 5 and are the policy this wiki will be linted against. If they look wrong, edit this file directly — do not edit the master playbook.

```yaml
Allowlist: {{ALLOWLIST}}
Denylist: {{DENYLIST}}
Tier tolerance: {{TIER_TOLERANCE}}
Verification threshold: {{VERIFICATION_THRESHOLD}}
Epistemic flags: {{EPISTEMIC_FLAGS}}
```

In plain English: the allowlist names sources this wiki actively prefers; the denylist names sources to refuse on sight; the tier tolerance is the floor below which a source is rejected (or accepted only with corroboration); the verification threshold is the corroboration count required for contested claims; the epistemic flags are domain-specific reading instructions that survive any source clearing the tier check.

<!-- INJECT: The tiering model section verbatim from source-discrimination.md (per assembly recipe step 1) -->

<!-- INJECT: Part 1 universal framework verbatim from source-discrimination.md (per assembly recipe step 1) -->

<!-- INJECT: Part 2 domain-relevant catalogs (per assembly recipe step 2) -->

<!-- INJECT: Part 3 anti-slop subsections (universal AI-slop + bad-faith always; disinfo/astroturf if applicable per assembly recipe step 3) -->

<!-- INJECT: Part 4 cross-source verification rules verbatim from source-discrimination.md -->

<!-- INJECT: Part 5 operational checklist verbatim from source-discrimination.md -->

<!-- INJECT: Part 6 indie / long-tail authoritative content verbatim from source-discrimination.md -->

## How to use this protocol

`protocols/ingest.md` step 1 and `protocols/grow.md` step 3 both invoke this protocol on every candidate source. The acceptance check is non-optional. If a source fails the check, log the rejection in `log.md` with format `## [YYYY-MM-DD HH:MM] reject | <source> | <reason>` and do NOT save the source to `raw/`. ACCEPT-WITH-FLAG sources are saved to `raw/` with the flag captured in frontmatter so downstream lint can re-evaluate.

For categories not covered by the catalogs injected above, fall back to the master playbook at `references/source-discrimination.md` in the wyndam plugin. The master is read-only from this wiki's perspective; revisions to the per-wiki policy are made here, in `protocols/source-quality.md`, not upstream.
~~~~

## TEMPLATE END
