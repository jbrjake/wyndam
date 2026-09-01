## When to load this file

Load when SKILL.md interview step 11 generates the wiki, and again from `schema-template.md` when populating the generated wiki's `CLAUDE.md`.

## Wikilink syntax

Three forms cover every link the wiki uses.

- Cross-reference between two wiki pages — `[[Page Name]]`. Example: `Renewable adoption is constrained by [[Grid Capacity]].`
- Aliased link, when the surface text differs from the page title — `[[Page Name|alias text]]`. Example: `Most projects rely on [[Lithium-Ion Battery Storage|battery storage]].`
- Source citation from a wiki page back into an artifact — `[[raw/<filename>]]`, full path including extension. Example: `Capacity factor numbers come from [[raw/2024-iea-renewables-report.pdf]].` A frame from an image run carries its topic directory too: `[[raw/grid-dashboard/03_capacity-panel.png]]`.
- Reference to model-authored commentary — `[[notes/<filename>]]`. A framing link, never a citation.
- **Derived support** — a claim this page inherited from another page rather than from an artifact: `via [[Page Name]]`, the word `via` immediately before the link. Example: `Grid curtailment rises with penetration, via [[Grid Capacity]].` A page link without `via` is navigation; a page link with it is support, and the page it names must itself cite the artifact. This is the honest form of what a wiki does anyway — inheriting phrasing from a page it does not re-cite, which is how one fabricated source reached four levels deep before anything noticed.

**Joint support and alternative support.** When one claim cites several artifacts, the default is **joint**: all of them are load-bearing, and withdrawing any one withdraws the claim. Write alternative support with the literal word `or` between the citations — `[[raw/a.pdf]] or [[raw/b.pdf]]` — meaning either alone would do. The default fails toward retraction on purpose: a retraction that should not have fired is loud and recoverable, and a claim that should have retracted and did not is silent.

> [!note]
> `[[raw/…]]` means **artifact** — bytes obtained from outside the model. `[[notes/…]]` means **commentary** the model wrote. A `notes/` path in `sources:` is a lint Error, and no citation chain may terminate there. A bare `[[Page]]` means navigation; `via [[Page]]` means derived support, and the page it names must itself cite the artifact. Links resolve by full path or fail; a basename guess is not a resolution. Inter-wiki links never carry a folder prefix.

## YAML frontmatter on every wiki page

Every page begins with this block. Every field below is present even when empty; lint flags missing keys.

```yaml
---
title:                 # human-readable page title, matches the H1
type:                  # from the page-type taxonomy (concept, entity, event, claim, etc.)
created:               # ISO-8601 date the page was first written
updated:               # ISO-8601 date of the last meaningful edit
sources:               # the one provenance field — quoted raw/ paths, never prose, never notes/
source-tier:           # min tier among sources backing load-bearing claims (1 = primary, 4 = unverified)
evidence-quality:      # strong | mixed | weak | contested
single-source: false   # true triggers a lint flag (load-bearing claim from one source)
aliases:               # alternate names for vocabulary normalization and search
see-also:              # cross-refs as wikilinks; backlink discipline applies
---
```

## Backlink discipline

Every linker is responsible for the backlink. If page A links to page B, page B's `see-also` must include `[[A]]`.

Example. `Grid Capacity.md` contains the line `Affects [[Renewable Adoption]].` The author of that edit must also open `Renewable Adoption.md` and add `[[Grid Capacity]]` to its `see-also` list. The lint protocol catches asymmetric links, but the linker fixes them at write time, not after.

## Dataview-friendly patterns

Drop these into `index.md` (or any dashboard page) verbatim. Field names match the frontmatter schema above.

Low-confidence pages:

```dataview
LIST
FROM ""
WHERE file.frontmatter["evidence-quality"] = "weak" OR file.frontmatter["evidence-quality"] = "contested"
SORT file.name ASC
```

Single-source pages:

```dataview
LIST
FROM ""
WHERE file.frontmatter["single-source"] = true
SORT file.name ASC
```

Recently-updated pages:

```dataview
LIST updated
FROM ""
WHERE updated
SORT updated DESC
LIMIT 10
```

Contested pages (frontmatter flag):

```dataview
LIST
FROM ""
WHERE file.frontmatter["evidence-quality"] = "contested"
SORT updated DESC
```

Page-type counts:

```dataview
TABLE WITHOUT ID type AS "Page type", length(rows) AS "Count"
FROM ""
WHERE type
GROUP BY type
SORT length(rows) DESC
```

## What this file deliberately omits

This is not a full Obsidian feature catalog. For complete Obsidian docs see https://help.obsidian.md/. Plugin recommendations beyond Dataview are out of scope; the wiki must remain readable in vanilla Obsidian with Dataview as the only required community plugin.
