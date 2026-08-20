# Seed-research techniques

## Contents

- [When to load this file](#when-to-load-this-file)
- [Query design](#query-design)
- [Source diversification](#source-diversification)
- [Snowballing from seed sources](#snowballing-from-seed-sources)
- [When to stop](#when-to-stop)
- [Recording the research trail](#recording-the-research-trail)
- [Anti-patterns](#anti-patterns)

## When to load this file

Load at SKILL.md interview step 4: the skill can do a small initial domain-research pass so its page-type-pack suggestions and canonical-vocabulary seed list are sharpened by what the public web actually says about the domain rather than by model priors alone. The interview-time pass is small (typically two or three queries), enough to confirm the domain's vocabulary is what the practitioners actually use rather than what a textbook calls it. Load again from inside the generated wiki by `protocols/grow.md` step 3 whenever the wiki needs to do auto-research — either pure auto-research (no seed sources at all) or the gap-filling sub-flow of an anchored run.

The companion file is `source-discrimination.md`: discrimination tells you what to accept once a candidate source is in hand; this file tells you how to find candidate sources in the first place. The two operate as a pipeline. Seed-research without discrimination produces a fast, undisciplined grab-bag of whatever ranks well; discrimination without seed-research produces a careful evaluation of whatever the model happened to remember from training. Both are required inputs for any non-trivial grow run, and the skill must keep both in scope when building the source set.

## Query design

Derive N=5 search queries from a topic plus the canonical-vocabulary entries already in `CLAUDE.md`. The five queries fall into five categories; the recommended cohort is at least one query from each of **Authority-finding, Critical, and Practitioner** before any **Definitional** or **Currency** query is added. Skipping the first three is the most common cause of a thin, sycophantic, recency-biased source set.

- **Definitional queries (use sparingly).** Examples: `what is X`, `X explained`, `X overview`, `X meaning`, `X definition`. These often return generic SEO content (the "ultimate guide to X" page-1 spam). Use as a starter only when the topic is genuinely unknown to you and you need orientation before designing better queries; do not let these dominate the cohort.
- **Authority-finding queries.** Examples: `X site:github.com`, `X site:edu`, `X "RFC"`, `X filetype:pdf`, `X site:arxiv.org`, `X "official documentation"`, `X site:gov`. Surfaces primary sources and authoritative documents (specs, papers, source code, official agency reports). The most powerful single category for elevating tier-1 sources into the cohort.
- **Critical queries.** Examples: `X criticism`, `X limitations`, `X controversy`, `X "doesn't work"`, `X "doesn't scale"`, `X failure mode`, `X retraction`, `X "considered harmful"`. Counters confirmation bias by surfacing the literature of disagreement. NEVER skip these for any non-trivial topic; a wiki page built from confirming sources only is an apologia, not a wiki.
- **Practitioner queries.** Examples: `X "how I"`, `X "I built"`, `X "lessons learned"`, `X postmortem`, `X retrospective`, `X "what went wrong"`, `X "in practice"`, `X "incident report"`, `X "war story"`. Surfaces indie expert content (the gwern/dan-luu/jvns kind described in `source-discrimination.md` Part 6). Often the deepest single-topic source on the open web lives behind one of these queries — the practitioner has done the thing, hit the edge cases, and written up the failure modes nobody else thought worth documenting.
- **Currency queries.** Examples: `X 2024..2026`, `X "latest"`, `X "deprecated"`, `X "obsolete"`, `X "as of 2025"`. Finds recent state and stale state. Critical for fast-moving fields (software, ML, security, public policy); less critical for fields whose foundations rarely move (most of mathematics, most of historical-archival work, doctrinal areas of older legal regimes).

A balanced default cohort for an unfamiliar technical topic: one Authority-finding, one Critical, one Practitioner, one Currency, one Definitional — in that priority order so that if budget is cut from N=5 to N=3, the three categories that survive are the three that produce the highest median tier of returned source. For a familiar topic where the model already has reliable priors, the Definitional slot can be replaced with a second Authority-finding query (often pairing the topic with a different primary-source venue: one `site:arxiv.org`, one `site:github.com`, etc.).

Compose queries from canonical-vocabulary terms in `CLAUDE.md`, not from model-generated synonyms. The vocabulary table is what the wiki has decided to treat as the right names for things; queries that drift from it surface sources that use different terminology and therefore frame the topic differently, which then has to be reconciled into the wiki's voice during the write step. Drift starts at query design and compounds; pin it down at the source.

Quote phrases that have a fixed-form term of art. `"differential privacy"` (with quotes) is a different query from `differential privacy` (without); the quoted version returns sources that use the term as a recognized concept, the unquoted version returns sources that happen to use both words near each other. The same applies to multi-word author names, code identifiers, and statute citations — quote them, or the search engine will lemmatize and tokenize them into noise.

## Source diversification

Per cohort, target at minimum: **one tier-1 OR tier-2 source + one indie/practitioner source + one critical/skeptical source**. These three diversification axes correspond directly to the three priority query categories above, and the mapping is intentional — a cohort that hits all three categories will, on average, satisfy the diversification floor without further work.

Avoid all-from-one-publisher cohorts even when that publisher is genuinely tier 1. A cohort sourced entirely from `nytimes.com` or entirely from `arxiv.org` carries publishing-house bias even if every individual source clears the acceptance gate; the wiki page built from it inherits the publisher's framing. Diversify the publisher set within tier 1-2 just as deliberately as you diversify across tiers.

Avoid all-recent or all-old cohorts. All-recent cohorts miss the foundational papers that the recent work assumes; all-old cohorts miss the corrections, retractions, and follow-up work that have happened since. The mix should reflect the actual citation graph of the topic: if a 2003 paper is cited by everything in the last decade, that paper belongs in the cohort even though a Currency query alone would not surface it. The inverse also holds — if a 1995 textbook explanation has been quietly superseded by a 2018 result that nobody got around to writing back into the textbook, the 2018 paper belongs in the cohort and the textbook is at most context.

A practical diversity audit: before starting to write the cohort's wiki pages, list the accepted sources with their publisher, year, and tier. If two of the three diversification axes are missing, return to step 3 and run gap-filling queries before any writing happens. Catching the gap before the pages are drafted is cheap; catching it after, via lint, requires re-sourcing and rewriting.

## Snowballing from seed sources

When the user provides 1-3 seed sources at invocation (the anchored mode in `protocols/grow.md`), do not immediately fire fresh queries. The seeds are themselves a query design. Extract from them, in order:

- **Their citations and links.** Read the bibliography or the inline links. Each cited source becomes a candidate; search the title or DOI to retrieve. This is the cheapest high-yield expansion of the source set.
- **Their unanswered questions and "future work" / "limitations" sections.** These are pre-formed Critical and Currency queries handed to you by the seed's own authors. Convert each to a search query verbatim or near-verbatim.
- **For papers, snowball forward AND backward.** Backward: the paper's own bibliography (citations FROM the paper). Forward: papers that cite this one (use Google Scholar's "Cited by" link, Semantic Scholar, or Connected Papers). Forward snowballing finds the corrections, replications, and refutations the original could not have predicted; backward snowballing finds the foundations.
- **For blog posts and articles, follow inline links and "see also" / "further reading" lists.** The author has already done the curation; the recommended-reading list at the bottom of a substantive post is often a higher-quality source set than any query you could design from outside.
- **For GitHub issues, follow linked PRs, sister issues, and `/cc` mentions.** A long issue thread typically links to the PR that closed it (the design decision), to sibling issues that surfaced related symptoms (the bug's actual scope), and to maintainers tagged for review (the people whose adjacent writing is also worth pulling in).
- **For mailing-list threads, follow the In-Reply-To chain in both directions.** A single archived message is rarely the whole conversation; the thread root usually frames the question and the latest reply usually has the resolution. Read the whole thread before treating any individual message as the source.
- **For interview transcripts and podcasts, identify the named people and search for their other writing.** The transcript is one data point from one conversation; the same expert's published papers, blog posts, or talks are typically denser primary material on the same topic.

After snowballing produces its own candidate set, then run gap-filling queries from the design rules above for whatever the seeds and their snowball did not cover. The yield ordering is reliable in practice: snowballed citations from a tier-1 seed beat a fresh Authority-finding query most of the time, because the seed's authors have already filtered for relevance to the topic. Treat snowballing as the first pass and fresh queries as the second.

A seed-source is a query in disguise. Two papers picked by a domain expert constitute a far better topic frame than five queries picked by a model that has not yet read anything in the area. When the user provides seeds, the auto-research budget for that cohort can usually shrink by half — the seeds have done part of the work that fresh queries would otherwise do.

## When to stop

Stop searching when ANY of the following hits:

- **Three consecutive WebSearches return only sources already cited.** The query set is exhausted — this query set, derived from this vocabulary, has stopped yielding new sources. It is not a finding about the topic: saturation of your own queries never licenses "adequately covered" or any other negative claim, which take the P6 route in `protocols/evidence.md`. Continue only if you have a specific reason (a known gap a query should reach but did not).
- **First 5 queries return only tier-3-and-below sources.** Either the canonical vocabulary is too generic (broaden the vocabulary and try again) OR the literature on this topic is genuinely thin. If broadening the vocabulary doesn't help, escalate to the user: "the literature on this topic seems thin — proceed with what we found, accept lower-tier sources for this batch, or refine the topic?" Do not silently lower the bar.
- **Cohort size limit reached.** Default 5 pages per cohort, lifted from the wiki's `growth-posture` setting. Once the cohort budget is exhausted, lint runs before the next cohort starts. More queries before lint is wasted effort because the queries cannot inform pages that have not been written yet.
- **User halts.** An explicit "stop" or comparable user instruction overrides every other condition.

The stop conditions are deliberately conservative. Over-searching wastes context and produces source-set noise; under-searching produces shallow wiki pages. The four conditions above mark the points where the marginal next search has the lowest expected yield.

A common mistake is to keep searching past the saturation signal because the cohort still feels thin. Thinness at saturation is information: the public web does not have a deep treatment of this specific framing. The right move is to either narrow the topic (split the cohort into two more specific sub-topics, each with its own search budget) or accept the thin coverage and flag the resulting pages with `evidence-quality: weak` per the lint protocol's vocabulary. Searching harder against a saturated topic does not produce more sources; it produces lower-tier sources that should not have entered the cohort in the first place.

## Recording the research trail

Every saved raw source carries the originating query in its frontmatter as `query-used: "..."`. The eight-field raw-source frontmatter spec in `protocols/grow.md` step 3 includes this field exactly so that later auditing can answer two questions:

- **Why was this source included?** The query that found it tells you what the model was looking for at the time. A source whose `query-used` is `X criticism` and whose content is glowing praise of X is a flag — either the query design was wrong or the source was misclassified.
- **Did our query design have a flaw?** Aggregate `query-used` values across a wiki section; if every page about a particular sub-topic came from a single query containing a loaded term, the section's framing has inherited that loading. The fix is to diversify the queries and re-source the section, not to re-write the pages without addressing the upstream cause.

The query trail is the receipts layer underneath the citation layer. Citations tell you what was used; queries tell you why those particular sources, and not others, were findable from where the model started looking. A wiki that tracks both layers can be re-grown later from the same starting conditions and produce a comparable source set; a wiki that tracks only citations cannot reproduce its own discovery path and therefore cannot debug it.

In practice the `query-used` field is also the cheapest input to a periodic source-set audit. Once a quarter, group raw notes by `query-used` and skim for query-design patterns: queries that produced only tier-3 sources, queries that produced sources later flagged as low-quality by lint, queries whose phrasing contains terms from outside the canonical vocabulary. Each of these is a fixable upstream problem that would otherwise show up only as scattered downstream symptoms.

Record the snowballed sources too. When a source enters the cohort because it was cited by a seed (rather than because it was returned by a query), set `query-used: "snowballed from <seed-id>"`. The audit needs to distinguish discovery paths even when there was no literal search query — a citation cycle inside the seed set is a different kind of risk from a confirmation-biased query, and the cycle is invisible if every snowballed source carries the same generic `query-used` value.

## Anti-patterns

The patterns below are common failure modes in seed research. Each one is recoverable if caught early; each one compounds if missed.

- **Confirmation-only searches.** Searching only for evidence supporting a hypothesis and never for evidence against it. The Critical query category exists specifically to counter this; if your cohort has zero Critical queries, you are confirmation-searching by default. The fix is structural (always reserve a query slot for criticism), not vibes-based.
- **Single-publisher reliance.** Every accepted source comes from the same publisher even if it's a tier-1 outlet. Diversify the publisher set within tier 1-2 just as deliberately as you diversify across tiers; a cohort entirely from `nytimes.com` is a Times-framing cohort even though every individual source passed the gate.
- **Recency-only bias.** Recent does not mean better. Foundational papers, settled doctrines, and stable specifications matter more than last week's blog post on most topics. The Currency category is one of five, not the dominant one. If your cohort skews to the last twelve months, you are missing the substrate the recent work assumes.
- **Domain-restriction overuse.** `site:` filters can hide the best sources. The canonical answer to a narrow technical question often lives on a personal blog (`gwern.net`, `danluu.com`, `jvns.ca`, an old phpBB thread, a Usenet archive) that no `site:edu` or `site:github.com` filter will surface. Use `site:` for a specific Authority-finding pass; never as the only search style.
- **WebSearching when the source is already in raw/.** Always grep `raw/` first before firing a fresh query. Re-fetching a source already on disk is wasted budget and creates duplicate raw notes that the lint protocol then has to reconcile. The cheapest source is the one already saved. The grep target is the source's URL or DOI in frontmatter, not its content; matching on content gives false positives whenever two sources cover overlapping material.
- **Trusting the first 3 results.** SEO and content farms dominate page 1 for many topics. Read past page 1 — page 4-5 is where the obscure-but-authoritative stuff often lives. The "obsessive expert" archetype in `source-discrimination.md` Part 6 explicitly tends to rank low because the author optimizes for being right rather than for traffic. Build the habit of scrolling.

A meta-anti-pattern worth naming separately: skipping this file entirely and "just searching." A grow run that generates queries on the fly without query-category discipline, without diversification targets, and without recording the query trail will produce a wiki that looks fine on first read and fails the first lint pass that checks source distribution. The discipline is cheap upstream and expensive to retrofit; spend the few seconds it takes to design the cohort properly the first time.

Two failure modes worth flagging because they look like virtues:

- **"Comprehensiveness" via query inflation.** Running ten queries instead of five does not produce a better wiki page; it produces five wiki pages' worth of source noise compressed into one. The N=5 budget is calibrated, not arbitrary. If five queries are not enough, the topic should be split into sub-topics with N=5 each, not handled with a bigger query budget on a single page.
- **"Recency" as a quality proxy.** A 2026-dated article ranks higher in many people's intuition than a 2014 article on the same topic, even when the 2014 article is the original primary source and the 2026 article is a third-hand summary of it. Date is metadata, not tier; treat it accordingly.
