# Page-types protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md interview step 11 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/page-types.md` and becomes the domain-specific page taxonomy that ingest, grow, and lint all consult for type rules. Unlike the other protocol templates, the body of this template is unusual: it contains an injection point — `{{PAGE_TYPE_PACK_BODY}}` — for content lifted from another reference (`page-type-packs.md`) at instantiation time, not just simple marker substitution. The skill must read the chosen pack section out of `page-type-packs.md` (possibly user-customized at interview step 4) and splice the entire pack body into the placeholder before writing the file.

## Substitution markers

The skill must replace every `{{...}}` marker below with the corresponding interview answer before writing the output. Only the two markers in this table appear in the template; renaming any of them silently will break the cross-check diff in Task 11's validation step.

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used here in the protocol's title line. | 3 |
| `{{PAGE_TYPE_PACK_BODY}}` | Full content of the chosen page-type-pack section: the pack's domain description, page-types table, raw-source types, and canonical vocabulary. Possibly user-customized at interview step 4. Lifted verbatim from `page-type-packs.md` at instantiation. | 4 |

## TEMPLATE START

~~~~markdown
# Page types — {{DOMAIN_NAME}}

## Contents

- [When this protocol applies](#when-this-protocol-applies)
- [Page types in this wiki](#page-types-in-this-wiki)
- [Universal frontmatter (every page regardless of type)](#universal-frontmatter-every-page-regardless-of-type)
- [Adding a new page type](#adding-a-new-page-type)
- [Mapping a wiki page to its type](#mapping-a-wiki-page-to-its-type)

## When this protocol applies

Every ingest, every grow, and every lint refers here for type rules. Ingest reads this file to pick the right type and frontmatter for a new page. Grow reads it to decide what kind of page each cohort entry should be. Lint reads it to verify that every page in `wiki/` declares a `type:` value drawn from the taxonomy below and carries the type-specific frontmatter the taxonomy requires.

## Page types in this wiki

The following page types are this wiki's taxonomy. Every page in `wiki/` belongs to one of these types and follows its frontmatter and linking rules.

{{PAGE_TYPE_PACK_BODY}}

## Universal frontmatter (every page regardless of type)

The fields below appear on every wiki page, no matter the type. This is listed inline so the human doesn't have to chase another file. The schema matches `references/obsidian-conventions.md` and the design spec section 5.4.

```yaml
---
title:
type:                  # from page-type taxonomy above
created:
updated:
sources:               # THE provenance field — quoted raw/ paths, nothing else
  - "raw/2024-iea-renewables-report.pdf"
source-tier:           # min tier among sources backing load-bearing claims
evidence-quality:      # strong | mixed | weak | contested
single-source: false   # true triggers lint flag
aliases:               # for vocabulary normalization
see-also:              # cross-refs as wikilinks
---
```

**`sources:` is the wiki's one provenance field.** A YAML list of **quoted** paths under `raw/` — quoted because artifact filenames contain spaces, paths rather than prose because provenance is read by a script, not by a person. Prose provenance is banned outright: no `pdf-on-disk:`, `fetch-method:`, `fidelity:`, `provenance-notes:`, or `on-disk-primaries:`. Six field names holding prose is the same as no provenance at all — the checks cannot be written against it. Per-artifact custody detail (`obtained`, `sha256`, …) belongs in that artifact's `.prov.yml` sidecar, never in page frontmatter.

Page-type-specific frontmatter (from the taxonomy above) is ADDITIVE to this universal set. So an ml-research `paper` page would have all 10 universal fields PLUS `arxiv-id`, `authors`, and any other paper-specific fields the taxonomy declares — never instead of, always in addition to.

## Adding a new page type

When a new kind of artifact starts appearing repeatedly and no existing type fits, extend the taxonomy:

1. Pick a name (lowercase, hyphenated, singular noun — e.g., `dataset`, `case-study`, not `Datasets` or `case_studies`).
2. Decide required frontmatter (4-8 type-specific fields is typical; these are added on top of the universal 10).
3. Decide linking conventions (wikilink prefix style if any, what other types it should link to in `see-also`, what backlink expectations apply).
4. Add a row to the page-types table above with name, purpose, required frontmatter, and linking conventions.
5. Optionally backfill: scan existing pages that informally fit this new type and migrate them so the taxonomy stays honest.

## Mapping a wiki page to its type

When ingesting or growing, decide page type by:

- The kind of artifact (paper → `paper`, person → `person`, technique → `technique`).
- When ambiguous, choose the most specific type that fits — prefer `benchmark` over `concept` for a named benchmark, prefer `dataset` over `resource` for a named corpus.
- When no type fits, EITHER add a new page type per [Adding a new page type](#adding-a-new-page-type) above, OR use the closest existing type with a note in the page itself explaining the imperfect fit (so the next reader knows the typing was a deliberate compromise, not a sloppy default).
~~~~

## TEMPLATE END
