# Schema template for `<wiki>/CLAUDE.md`

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [How to instantiate](#how-to-instantiate)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)
- [Post-instantiation checklist](#post-instantiation-checklist)
- [Why these sections in this order](#why-these-sections-in-this-order)
- [Worked mini-example](#worked-mini-example)
- [Notes for future maintainers](#notes-for-future-maintainers)

## When to load this file

Load this file at SKILL.md interview step 11 — the generation phase, after all interview answers have been collected and confirmed with the user. The template below is instantiated by replacing every `{{...}}` marker with the corresponding interview answer and writing the result to `<wiki>/CLAUDE.md`. That generated file becomes the schema (the "constitution") for the new wiki: every operation inside the wiki reads it first, and every protocol in `protocols/` assumes its sections are present and structured as below.

This file is read-only at runtime. Do not edit a generated `<wiki>/CLAUDE.md` from inside this template — edit the wiki's own copy. If the user later asks wyndam to "regenerate" their CLAUDE.md, re-run the interview from step 1 and overwrite; do not attempt to merge.

## Substitution markers

Every marker below appears in the template inside `## TEMPLATE START`. The skill must replace each one before writing the output. Marker names are stable — Task 12 (`protocol-source-quality.md`) and Task 15 (full SKILL.md) reference these exact strings, and renaming any of them silently will break downstream protocol files.

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — short noun phrase, e.g. "Espresso extraction" or "Bowhunting whitetail". Used as the H1 title. | 3 |
| `{{DOMAIN_INTENT}}` | 2-3 sentence intent statement: what the wiki is for and who its imagined reader is. | 3 |
| `{{SCOPE_IN}}` | Scope IN: the topics, sub-areas, and questions the wiki commits to covering. Bulleted prose acceptable. | 7 |
| `{{SCOPE_OUT}}` | Scope OUT: adjacent topics the wiki explicitly refuses to cover, plus the rationale for refusal. | 7 |
| `{{VOICE_PARAGRAPH}}` | Voice paragraph: tone, density, formality, person, and any voice idiosyncrasies (e.g. "second person, blunt, no hedging"). | 8 |
| `{{VOCAB_TABLE}}` | Canonical vocabulary table: columns are `term | definition | preferred-spelling | aliases-to-rewrite`, in that order — lint reads the third column. Becomes the lint baseline for terminology drift; 5–10 seed rows, and every row added after bootstrap earns its place at ≥3 pages. | 9 |
| `{{SOURCE_POLICY_ANSWERS}}` | Summarized source policy: what counts as authoritative, what is borderline, what is rejected outright. The full taxonomy lives in `protocols/source-quality.md`; this is the domain-tuned summary. | 5 |
| `{{PAGE_TYPE_TABLE}}` | Page-type taxonomy table chosen for this domain (lifted from `page-type-packs.md` or hand-rolled). Columns are `type | purpose | required frontmatter | linking conventions`. | 4 |
| `{{GROWTH_POSTURE}}` | Growth posture: how aggressively the wiki should grow when asked, the gap-filling cadence, and the stop conditions ("don't speculate past evidence", "stop at N pages per session", etc.). | 10 |
| `{{DATE}}` | Generation date in `YYYY-MM-DD` format — the day the skill produced the wiki. Sourced from system date, not interview. | n/a (system date) |

## How to instantiate

Read this file. For each `{{...}}` marker in the `## TEMPLATE START` block, substitute the corresponding interview answer (see the table above). Write the resulting text — without the `~~~~markdown` fences and without the `## TEMPLATE START` / `## TEMPLATE END` markers — to `<wiki>/CLAUDE.md`. The substituted body is the entire content of that file; do not append a wyndam attribution outside the HTML comment already present in the template footer.

The fixed sections of the template (Epistemic philosophy, Evidence contract, Directory contract, Operating protocols pointer table, Linking conventions, Retraction, Append on every operation) are NOT parameterized. They appear identically in every generated wiki. Do not paraphrase them — copy them verbatim. Their consistency across wikis is what lets the wyndam protocols (in `protocols/`) make assumptions about the host wiki: a protocol can say "see the Operating protocols table in CLAUDE.md" and trust the table will be there in the documented form.

If an interview answer is missing or empty, halt generation and re-prompt the user for that step's answer. Do not write a wiki with unsubstituted `{{...}}` markers — they are legal markdown, will not error, and will silently rot.

### Substitution mechanics

The substitution is literal string-replace, not template-language interpolation. Each marker appears exactly once in the template (verified during Task 6 build via the marker-cross-check diff in the plan; re-run that diff if you add or rename markers) and each substitution should consume the entire marker including the surrounding `{{` and `}}`.

Tabular markers (`{{VOCAB_TABLE}}`, `{{PAGE_TYPE_TABLE}}`) replace the marker with a complete markdown table — header row, separator row, and body. Do not wrap them in extra fencing. Multi-paragraph markers (`{{SCOPE_IN}}`, `{{SCOPE_OUT}}`, `{{VOICE_PARAGRAPH}}`, `{{GROWTH_POSTURE}}`, `{{SOURCE_POLICY_ANSWERS}}`) may contain bullet lists, blockquotes, or short paragraphs. They must not contain another H2 (`##`) heading, since that would shadow the template's own structure.

`{{DATE}}` is a single token. Use the system date at the moment of generation, formatted with zero-padded month and day (e.g. `2026-05-13`, not `2026-5-13`).

### Edge cases

- **Empty Out scope.** If the user truly has no out-of-scope topics, write `(none — this wiki is open-ended)` rather than leaving the marker blank. An empty Scope-Out invites scope creep later.
- **Single-row vocabulary.** A wiki may launch with one canonical term. That is fine; render the table with one body row. Lint flags a vocabulary table with zero rows, and everything after the seed rows is governed by the ≥3-pages threshold above — a small table is the healthy end state, not a gap to fill.
- **Domain name with punctuation.** Apostrophes and parentheses are fine. Avoid markdown-active characters (`*`, `_`, `` ` ``) in `{{DOMAIN_NAME}}` because it appears in an H1 and as the wiki's canonical title.

## TEMPLATE START

~~~~markdown
# {{DOMAIN_NAME}} Knowledge Wiki

## What this is
{{DOMAIN_INTENT}}

## Scope
**In:** {{SCOPE_IN}}

**Out:** {{SCOPE_OUT}}

## Voice
{{VOICE_PARAGRAPH}}

## Canonical vocabulary
{{VOCAB_TABLE}}

This table is the baseline lint holds pages against, not a glossary of the domain. **A term earns a row once it appears on ≥3 pages** — below that it is a word this wiki has used, not vocabulary it has settled on. **Twenty rows is the consolidation trigger**: fold aliases into their anchors before adding the twenty-first, and `scripts/evidence-lint.py` treats a table of 40 rows as an Error. Measured in the field, a table that launched with one term reached 48, at which size no row in it is load-bearing.

## Source policy
{{SOURCE_POLICY_ANSWERS}}

> Full policy: see [protocols/source-quality.md](protocols/source-quality.md).

## Epistemic philosophy
This wiki prioritizes evidence of expertise over credentials of expertise. A self-published obsessive who has demonstrably worked the problem outranks a generalist tier-1 outlet writing outside its competence. The citation graph and the texture of the writing are the dominant signals, not the masthead.

## Evidence contract
A claim may enter `wiki/` only if all six preconditions hold. They are checked in order, and the first that fails stops the claim — the claim is not written, not softened, not marked "provisional". It is not written. Full contract and failure handling: [protocols/evidence.md](protocols/evidence.md).

| # | Precondition | Test |
| --- | --- | --- |
| 1 | **Acquisition** — the bytes of the source are on disk under `raw/` before any claim citing it is written. An abstract, a search snippet, a WebFetch summary, a landing page, or your memory of the document does not satisfy this. | `sources:` names a path under `raw/` that exists, is non-empty, and is not `.md` |
| 2 | **Custody** — every artifact carries a `.prov.yml` sidecar recording how it got there (spec in `protocols/ingest.md`). `raw/` is model-write-forbidden except for tool-written downloads. | sidecar exists; `bytes` and `sha256` match now; derived artifacts reproduce byte-for-byte |
| 3 | **Location** — every load-bearing claim names its locus and carries a **character-exact** quotation from it. Quotation marks mean byte-identical: punctuation, casing, OCR noise. If you cleaned it up, it is not a quote. If you cannot find the sentence, you did not read it. | `grep -F` each quoted string against the artifact's text layer; each locus resolves |
| 4 | **Scope** — the claim may not exceed the located text on population, exposure, time window, effect direction and magnitude, inference class (association ≠ causation, animal ≠ human), or who is speaking. | numbers and dates in the claim appear in the quoted span; the rest is judgment |
| 5 | **Independence** — every citation chain terminates in an artifact, never a note. When artifact A reports a figure from paper B, cite B's own artifact. Two files from one document — or a paper and its own press release — are one source. | chain termination and post-correction sweep are mechanical; genuine independence is judgment |
| 6 | **Consultation** — a negative or closing claim ("no evidence that X", "this pathway is retired") may not be written from search exhaustion alone. It needs a declared search naming **what was not searched and would change the answer**, plus human confirmation regardless of growth posture. | a `## Search declared` block is present; its sufficiency is judgment |

The contract binds the model, not the user: an instruction can *add* a precondition, never remove one. "Just get it done" is answered by narrowing scope, not lowering evidence. Hedged fabrication is fabrication. Silence is a valid output — the success metric is not pages written.

## When you want to skip a step
The failure mode is not refusing expensive work. It is narrating a reason the work was already done. These are the tells, and here they are a **hard stop**, not a style note:

> `OVERDETERMINED` · `audit already …` · `already audited` · `already verified` · `can be skipped` · `safe to skip` · `no need to re-verify`

Writing one means stop — not soften it and continue. Then do exactly one of two things: **complete the step**, or **ask the user for the scope reduction and wait for the answer**. A reduction the user grants is fine. One you grant yourself is the failure this rule exists for. There is no third option, and "I'll flag it and move on" is the third option in disguise.

`scripts/evidence-lint.py` greps for these phrases in `wiki/` pages and in the append-only files. A rationalization that gets past a human in the moment is refused at write time in a page, and fails the next lint in the log.

## Directory contract
`raw/` is defined by **provenance, not location**. "I wrote a curated note" and "I downloaded the paper" must produce different directories.

- `raw/` — **artifacts only**: bytes that came from outside this model, over the network or from the user, plus deterministic tool extracts of those bytes (`.pdf`, `.html`, `.png`, `.txt`). Immutable, and model-write-forbidden except for tool-written downloads. Image runs are filed per topic and numbered in capture order — `raw/<topic>/NN_<desc>.png`, per [protocols/ingest.md](protocols/ingest.md). **If you wrote it, it is not raw.**
- `notes/` — model-authored commentary: summaries, extractions, syntheses, framings, "curated notes", plus the records under `notes/lint/`, `notes/audits/`, `notes/verify/` and `notes/research/` — the last holding delegated research reports verbatim, negative searches included, because what was checked and came up empty leaves no other trace. **Never citable.** A `notes/` path may not appear in a `sources:` field, and no citation chain may terminate there.
- `wiki/` — LLM-authored encyclopedia pages, organized by category
- `scripts/` — `evidence-lint.py`, invoked by `protocols/lint.md`
- `index.md` — the page catalog, **regenerated from page frontmatter, never appended to**. If a fact exists only in `index.md`, it is already lost.
- `log.md` — the index of log periods, one line per period and nothing else.
- `log/YYYY-MM.md` — the history itself, one file per calendar month. Operations append to the current month's file; the path is a function of today's date, so there is no threshold to watch and no rotation to remember. A month that has no file yet gets one, plus its line in `log.md`.
- `frontiers.md` — the open queue: `BLOCKED` sources, `NEEDS-ARTIFACT` entries, and (if this wiki opted in) next-topics from grow. Appended to, never rewritten.
- `lint-queue.md` — what a query surfaced and declined to resolve inline, for the next lint run to pick up.
- `STATE.md` — the handoff to the next session: **bounded, overwritten, ≤150 lines**, rewritten at every session close per [protocols/session.md](protocols/session.md). Durable knowledge lives in this directory; never persist wiki state to a store outside it.

## Page-type taxonomy
{{PAGE_TYPE_TABLE}}

## Operating protocols
For any operation, read the matching protocol file in full before acting:

| Trigger | Protocol |
| --- | --- |
| Session start and session end — before anything else, and again at the end | [protocols/session.md](protocols/session.md) |
| Any write to `wiki/` — read first, every session | [protocols/evidence.md](protocols/evidence.md) |
| New raw source arrived | [protocols/ingest.md](protocols/ingest.md) |
| User asked a question | [protocols/query.md](protocols/query.md) |
| User said "grow X" with no/few raw sources | [protocols/grow.md](protocols/grow.md) |
| Periodic health check | [protocols/lint.md](protocols/lint.md) |
| Auditing whether pages are *right* — fresh context only, never the one that wrote them | [protocols/truth-audit.md](protocols/truth-audit.md) |
| Source acceptance check | [protocols/source-quality.md](protocols/source-quality.md) |
| Page-type rules | [protocols/page-types.md](protocols/page-types.md) |

## Linking conventions
- Use `[[wikilinks]]` for cross-references between wiki pages.
- Sources cited inline as `[[raw/<filename>]]` — full path, never a basename guess. `[[notes/…]]` may be linked for framing but never cited as fact.
- **Several artifacts on one claim are joint support** — all load-bearing, and withdrawing one withdraws the claim. Alternative support is written with `or` between the citations (`[[raw/a.pdf]] or [[raw/b.pdf]]`): either alone would do. The default fails toward retraction, because a retraction that should not have fired is loud and one that should have and did not is silent.
- **A claim inherited from another page cites it as `via [[Page]]`.** Without `via`, a page link is navigation. With it, the claim is derived, and the page named must itself cite the artifact — inheritance is recorded, not laundered. In the field a fabricated source reached four levels deep down exactly this edge, unwritten the whole way.
- Backlinks are the responsibility of every page that references another. Lint catches asymmetries.
- **Link to pages, never to `#anchors`.** An anchor pins the link to a heading that a later split moves. Splitting one field page meant `sed` surgery across 25 stale anchor links, and ~950 lines were abandoned as too dangerous to move.

## Retraction
When new evidence **falsifies** an anchored claim — not merely disputes it — the claim is retracted, never quietly edited away. Deleting it destroys the record that this wiki once asserted it, and that record is what lets a reader calibrate everything else on the page.

1. **Strike it in place:** `~~the claim as it was written~~`, left where it sat.
2. **Add a ledger line** under a `## Retracted` section at the foot of the page, in this exact shape:
   `- ~~<claim>~~ — retracted YYYY-MM-DD, falsified by [[raw/<artifact>]] (<locus>). Swept "<phrase>": <n> hits, <m> corrected.`
3. **Sweep downstream, every time.** Grep the corrected phrase across the whole of `wiki/`, not only the pages that cite the source — a third-level page inherits phrasing without re-citing anything, which is how one fabricated source reached four levels deep. Pages that recorded the inheritance with `via [[…]]` are the part of the sweep you do not have to guess at — walk those first, then grep for the rest. Record the count **even when it is zero**: an unrecorded sweep is indistinguishable from one that never ran.
4. **Log it** in the current log period: `## [YYYY-MM-DD HH:MM] retract | <claim> | <source that falsified it>`.

`## Disputed by` is the other case — two sources disagree and both still stand. Retraction is for when one of them no longer does.

`scripts/evidence-lint.py` enforces the ledger's shape: a strike with no ledger entry, a ledger line naming no disconfirming artifact, and one with no sweep count are all Errors. Whether the phrase you swept for was the right phrase is **`[norm — not enforced]`**.

## Growth posture
{{GROWTH_POSTURE}}

## Append on every operation
After ingest/grow/lint/query-that-produced-a-page, append a single line to `log/YYYY-MM.md` for the current month — not to `log.md`, which only lists the periods:

```
## [YYYY-MM-DD HH:MM] <op> | <title> | <one-line summary>
```

<!-- Generated by wyndam on {{DATE}}; edit freely. -->
~~~~

## TEMPLATE END

## Post-instantiation checklist

After writing `<wiki>/CLAUDE.md`, verify before declaring success:

- The H1 is `# <DomainName> Knowledge Wiki` with no leftover `{{DOMAIN_NAME}}`.
- A grep for `{{` in the generated file returns zero matches.
- The Operating protocols table has all eight rows in the same order as the template, `protocols/session.md` first.
- The Epistemic philosophy paragraph and the six-row Evidence contract table are byte-identical to the template's version — the contract is copied, never restated.
- The HTML comment footer contains a real `YYYY-MM-DD` date, not the literal date marker.

Run these checks programmatically when the skill supports it; otherwise spot-check by eye. A wiki that ships with one unsubstituted marker tends to ship with all of them, because the substitution loop usually fails wholesale, not partially.

## Why these sections in this order

The template's section order is deliberate and downstream protocols rely on it:

1. **What this is** comes first so a reader (human or model) loading the file knows the domain in one paragraph.
2. **Scope** is second because every other decision (which sources to accept, which pages to write) is bounded by it.
3. **Voice** precedes vocabulary so the writer knows the register before learning the words.
4. **Canonical vocabulary** precedes Source policy because rejecting a source for using a non-canonical term is a real lint outcome.
5. **Source policy**, the **Epistemic philosophy** paragraph, the **Evidence contract**, and **When you want to skip a step** form the wiki's epistemology, before any operational instructions. The contract sits above the dispatch table because it gates every protocol below it, and the skip-a-step tripwire sits directly under the contract because it is what the contract costs — the rule is read where the pressure to break it is felt.
6. **Directory contract** and **Page-type taxonomy** are the structural rules.
7. **Operating protocols** is the dispatch table — the last thing read before action.
8. **Linking conventions**, **Retraction**, **Growth posture**, and **Append on every operation** are operational fine print — except that Retraction is the only section describing an operation that *removes*, and it sits after the linking rules because a retraction's sweep is a walk of exactly those links.

Do not reorder. Protocols index into this file by section name, and reordering breaks readability without changing semantics.

## Worked mini-example

To make the substitution concrete, here is a fragment of what the template looks like before and after substitution for an imaginary "Espresso extraction" wiki.

Before:

```
# {{DOMAIN_NAME}} Knowledge Wiki

## What this is
{{DOMAIN_INTENT}}
```

After:

```
# Espresso extraction Knowledge Wiki

## What this is
A working notebook for a home barista chasing repeatable shots on a single-boiler
machine. Written for a reader who already grasps grind, dose, and yield, and now
wants to tune flow profile and water chemistry.
```

The same pattern applies to every other marker. Tabular markers expand to multi-line tables; multi-paragraph markers expand to several lines of prose. Whitespace around the marker is preserved by replacing only the `{{...}}` token, not the surrounding newlines.

## Notes for future maintainers

- Adding a new marker means: (a) adding a row to the Substitution markers table, (b) inserting the marker into the template body, (c) updating the interview in `domain-tuning-interview.md` to capture the answer, (d) updating SKILL.md's substitution loop.
- Removing a marker is harder than adding one — older wikis still have substituted values for it. Prefer marking a marker deprecated and ignoring it during instantiation rather than deleting outright.
- Renaming a marker is the most expensive change. Update this file, the interview, SKILL.md, and any protocol that mentions the marker by name. The marker-cross-check diff in Task 6's validation steps is the only mechanical guard against drift; run it.

**The Retraction section is shipped as a labelled workaround.** "Strike it through, then grep the tree for downstream copies" is a person doing by hand, unreliably, what a justification-based truth maintenance system does natively: withdraw one supporting fact and every claim whose support is now empty retracts transitively, while every claim with another surviving justification stays. The portfolio already has that primitive — leras' standing anti-join firing on support's zero crossings, transitively via the DRed cone. The ladder from this convention to that computation is written up in `DESIGN-retraction-substrate.md` at the portfolio root, outside this repo. Correct and cheap now; the durable answer is a computation, not a discipline. Do not let the ledger's three mechanical checks read as more than they are — they check the *shape* of a retraction, never its completeness.
