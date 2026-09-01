# Query protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md interview step 11 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/query.md` and becomes the workflow the wiki executes whenever the user asks a question the wiki should be able to answer. Query is the read-side counterpart to `protocols/ingest.md` and `protocols/grow.md`: those two grow the corpus, this one consumes it. The protocol is tightly coupled to `protocols/grow.md` (auto-route when a claim isn't in the wiki yet) and `protocols/lint.md` (queue contradictions or gaps surfaced mid-answer).

## Substitution markers

The skill must replace every `{{...}}` marker below with the corresponding interview answer before writing the output. Only the two markers in this table appear in the template; renaming any of them silently will break the cross-check diff in Task 10's validation step.

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used here in the protocol's title line. | 3 |
| `{{VOICE_PARAGRAPH}}` | Wiki voice paragraph captured during the interview. Pasted verbatim into Active configuration so step 4's synthesis matches the rest of the wiki's prose. | 8 |

## TEMPLATE START

~~~~markdown
# Query protocol — {{DOMAIN_NAME}}

## Active configuration

**Wiki voice:** {{VOICE_PARAGRAPH}}

The synthesis at step 4 below references this value. When you write an answer, the prose style should match the voice paragraph above — same register, same hedging conventions, same first/third-person posture. If your draft answer doesn't match, rewrite before showing the user.

## When this protocol applies

The user asks any question that the wiki should be able to answer. Trigger phrases include direct questions ("what is X", "why does X", "how does X compare to Y"), comparison requests ("contrast X and Y"), and synthesis requests ("summarize what we know about X"). If the user instead asks to add new content, route to `protocols/ingest.md` or `protocols/grow.md` rather than this protocol.

## The query workflow

1. **Read `index.md` to identify candidate pages.** Match keywords from the question against page titles and one-line summaries. Build a shortlist of 3-7 pages most likely to contain the answer. If `index.md` returns zero candidates, jump straight to step 3's growth-opportunity branch — the wiki has no entry point for the question.
2. **Read those pages in full.** Don't skim. Note where wikilinks point — follow at least one level for additional context, since the answer often lives in the linked page rather than the candidate page itself. Track which pages contributed material; you'll cite them at step 4.
3. **If the answer requires a claim not in the wiki:** treat as a growth opportunity. Two branches based on growth-posture from `CLAUDE.md`:
   - **Refuse-and-ask (default):** respond with "this isn't in the wiki yet — want me to grow it?" and stop. Do not invent the missing claim from model memory. Wait for the user's go-ahead before doing any source acquisition.
   - **Auto-route (if growth-posture is `autonomous`):** invoke `protocols/grow.md` directly with the missing claim as the topic phrase. After grow returns, restart this query workflow at step 1 with the freshly-written pages now in scope.
4. **Synthesize the answer.** Use the wiki voice from Active configuration above. Cite with `[[wikilink]]` to wiki pages and `[[raw/...]]` to ultimate sources. Every claim cites either a wiki page (which itself cites raw) or a raw source directly — see Citation discipline below for the no-memory rule. Order the answer so the load-bearing claim lands first; supporting context follows.
5. **If the answer surfaces a contradiction or gap:** append a note to the lint queue. Don't try to resolve it inline. The format is a single line appended to `lint-queue.md`, which bootstrap created: `## [YYYY-MM-DD HH:MM] query-surfaced | <page-or-pages> | <one-line description>`. If it is somehow absent, create it and say so — its absence is a bootstrap defect, not a normal branch, and `scripts/evidence-lint.py` reports it as one. The next lint run will pick it up. Resolving contradictions mid-answer mixes the read-side and write-side workflows in a way that confuses the audit trail.
6. **Append the query to the current log period** (`log/YYYY-MM.md`). Format: `## [YYYY-MM-DD HH:MM] query | <one-line question> | <one-line answer summary>`. The one-line answer summary is the headline claim from step 4, not the full prose. The log line is what the lint protocol later inspects to detect repeated questions on the same topic — a signal that a synthesis page may be worth filing back per the section below.

## Citation discipline

Every claim in an answer cites either a wiki page (which itself cites raw) or a raw source directly. NO memory-only answers. If you can't find a source for a claim, say "I don't have a wiki source for X" rather than inventing one. The phrase "I recall that..." or "it's generally known that..." is a smell — both indicate the model is reaching past the wiki into pretraining memory, which defeats the wiki's reproducibility guarantee.

Three concrete rules:

- A claim with a `[[wikilink]]` citation is grounded only if the linked page exists AND that page itself cites at least one `[[raw/...]]` source. Lint catches violations of the second half retroactively; query is responsible for the first half live.
- A claim cited directly to `[[raw/...]]` is acceptable when the wiki has no synthesis page yet. This usually signals a candidate for the file-back-to-wiki rule below.
- If two sources disagree, cite both and name the disagreement explicitly ("X says A; Y says B"). Do not silently pick a side. The disagreement also goes to the lint queue per step 5.

## File the answer back into the wiki when valuable

Quote-from-spec rule (verbatim): "Good answers are filed back into the wiki as new pages rather than lost in chat history, so explorations compound."

Concrete trigger: if the answer required ≥3 wiki pages to assemble AND the user signals it was useful (explicit thanks, follow-up "save that", or asks a related question that would benefit from the synthesis existing on disk), propose creating a new synthesis page in `wiki/<category>/`. The proposal names the suggested page slug, the category it belongs in, and the 3+ pages it would synthesize. If the user accepts, the synthesis page is written via `protocols/ingest.md` with the answer as its source-of-record and the contributing pages listed in its frontmatter. The next time the same question lands, step 1 surfaces the synthesis page directly and the assembly cost drops to zero.

## Failure handling

- **No candidates from `index.md` and the user declined growth.** Log the query at step 6 with `query-unanswered` substituted for `query` in the log header. Surfacing repeated unanswered queries at lint time is how the wiki notices a topic area it should grow on its own initiative.
- **Candidate page exists but cites no `raw/` sources.** Treat the page as ungrounded for the purposes of this answer. Either cite the underlying raw source if the page links to one elsewhere, or refuse the claim and queue the page for lint. Do not paraphrase an unsourced wiki page into the answer; that launders the lack of grounding through one more hop.
- **Wikilink target referenced from a candidate page is missing.** Demote the missing link mentally for the read pass — the candidate page has a known orphan-target and lint should already be catching it. Do not stop the query; just log the broken link to the lint queue alongside any other gaps surfaced at step 5.
- **Two candidate pages disagree with each other.** This is the contradiction case from Citation discipline. Cite both pages, name the disagreement, and queue it. Do not pick a winner inline.

## Worked example: a 3-page synthesis answer

User asks: "does pre-infusion help on dark roasts?"

Step 1 (candidates): `index.md` grep on `pre-infusion` returns three candidates — `wiki/concepts/pre-infusion.md`, `wiki/concepts/pre-infusion-by-roast.md`, `wiki/concepts/channeling.md`.

Step 2 (read in full): all three pages read end-to-end. `pre-infusion-by-roast.md` wikilinks out to `wiki/concepts/extraction-yield.md`; that page is read too because step 2 requires following at least one wikilink hop.

Step 3 (growth check): the answer can be assembled from existing pages — no missing claim, no growth needed.

Step 4 (synthesize): "Yes, on dark roasts. A 5-second pre-infusion at 3 bar reduces channeling [[pre-infusion]] [[channeling]], which on dark roasts translates to a more even extraction without the sourness penalty light roasts incur from longer pre-infusions [[pre-infusion-by-roast]]." The voice matches the wiki's standing register from Active configuration.

Step 5 (lint queue): no contradictions surfaced. Skipped.

Step 6 (log): appended `## [2026-05-13 14:22] query | does pre-infusion help on dark roasts | yes for dark roasts; inverts on light roasts`.

File-back-to-wiki check: the answer required four pages to assemble (≥3 trigger met). User replies "thanks, that's exactly what I needed" — useful-signal met. The protocol proposes creating `wiki/concepts/pre-infusion-dark-vs-light.md` as a synthesis page. User accepts; the synthesis page is queued for the next ingest cycle.
~~~~

## TEMPLATE END

## Notes for future maintainers

The 6-step count is deliberately shorter than ingest's and grow's 8-step counts — query is a read protocol and skips the source-acquisition and write-back steps that dominate the other two. The file-back-to-wiki section is the bridge that turns query into an occasional ingest, which is how the wiki accumulates synthesis pages over time without the user having to remember to ask for them. Step 3's auto-route branch is the only place in the protocol set where one protocol invokes another mid-flight; if that contract changes, both this file and `protocols/grow.md`'s "When this protocol applies" section need updating in the same commit.
