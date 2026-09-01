## Contents

- When to load this file
- The tiering model
- Part 1 — Universal framework
- Part 2 — Source-type catalogs
- Part 3 — Anti-slop heuristics
- Part 4 — Cross-source verification rules
- Part 5 — Operational checklist
- Part 6 — Indie / long-tail authoritative content
- Generating the per-wiki source-quality.md

## When to load this file

Load at SKILL.md interview step 5, when the skill asks the user about source policy for their domain (allowlist, denylist, verification threshold, epistemic flags). Load again at the generation phase to populate the new wiki's `protocols/source-quality.md` per the assembly recipe in the final section. The file is the master playbook; per-wiki source-quality files are derived specializations of it.

## The tiering model

Every source has a final tier from 1 (best) to 5 (refuse). The tier is computed, not assigned by category alone:

```
final_tier = source_type_baseline
           + expertise_tell_adjustments
           + citation_graph_adjustments
           − bad_faith_deductions
           − slop_signal_deductions
```

A peer-reviewed paper starts at tier 1. It can drop to tier 4 if the venue appears on a current predatory-journal list (Cabells Predatory Reports or Stop Predatory Journals), the paper is retracted, or the authorship pattern is gift-authorship-for-citation-trade. A random blog post starts at tier 4. It can rise to tier 1 if the author has demonstrated expertise in the domain, the content shows depth that could only come from doing the thing, and canonical sources cite the post.

The framework rewards EVIDENCE of expertise, not credentials per se. A PhD writing a content-marketing puff piece is tier 4 for that piece. An undergraduate who reverse-engineered an undocumented protocol over six months and posted the writeup is tier 1 for that protocol.

## Part 1 — Universal framework

**Primary, secondary, tertiary.** Primary sources are the original artifact: the law, the dataset, the paper, the patent, the firsthand account, the source code. Secondary sources analyze, synthesize, or contextualize primary sources: review articles, monographs, investigative journalism, expert commentary. Tertiary sources summarize secondary literature: encyclopedias, textbooks, wikis. The wiki you are building IS tertiary. It must cite primary or secondary sources. It must not cite other tertiary sources as authority. Wikipedia citing Britannica citing Wikipedia is the failure mode.

**Tier definitions.**

- **Tier 1 — primary or top-quality secondary; cite freely.** The original document, a Cochrane review, an AP wire story, a peer-reviewed paper from a reputable venue, official maintainer documentation.
- **Tier 2 — high-quality secondary; cite freely with attribution.** Major newspaper news desk reporting, established expert blog with citation graph, university-press monograph, well-regarded technical book.
- **Tier 3 — use with attribution and corroboration.** Specialist trade press, opinion writing in a tier-2 outlet, conference talks without published proceedings, single-source investigative pieces awaiting confirmation.
- **Tier 4 — cite only as evidence of itself.** Partisan press, advocacy "research", marketing material, press releases. The claim becomes "Outlet X said Y" rather than "Y is true."
- **Tier 5 — refuse.** Known disinformation networks, predatory journals, content-farm SEO, fabricated transcripts, sites repeatedly caught publishing material later retracted without correction.

**Provenance criteria.** When evaluating a source, check:

- **Author identity.** A real name, or a pseudonym with a track record longer than the article. "Editorial team" with no names is a flag.
- **Verifiable credentials or domain track record.** Credentials are sufficient but not necessary; track record is necessary. The track record can be papers, code, talks, prior posts, professional reputation, or a citation footprint.
- **Institutional affiliation, or visible independence from one.** Either is fine. What is not fine: an outlet that pretends to independence while drawing payment from the entities it covers.
- **Disclosed conflicts of interest.** Sponsored content labeled, advisory roles disclosed, equity stakes mentioned. Absence of disclosure is itself information.
- **Corrections policy.** A page describing how the outlet handles errors, with examples of past corrections. The Times runs a corrections column; the content farm runs nothing.
- **Retraction history.** Has the outlet retracted previous claims? Quietly, loudly, or never? "Never" on a high-volume outlet means they're not catching their errors.
- **Citation graph.** Who cites this source, and who does the source cite? An outlet only ever cited by other outlets in the same political tribe is a tribal signal-boost network, not an independent voice.

## Part 2 — Source-type catalogs

The catalogs below synthesize consensus across Wikipedia's Reliable Sources Perennial list, Ad Fontes Media, AllSides, NewsGuard, and Cochrane methodology. No single arbiter is treated as authority; convergence across them is the signal. Where they disagree on a borderline outlet, the disagreement itself is information and the source goes one tier lower than its highest rating.

A note on the arbiters themselves. Wikipedia's RSP is a community-maintained list with explicit reasoning logs visible in the talk pages — useful as an audit trail even when the conclusion is debatable. Ad Fontes and AllSides apply published rubrics with stated political-bias caveats; their bias-axis ratings should be treated as hypotheses to verify, not verdicts. NewsGuard is a commercial service with its own methodology and its own critics. Cochrane is the gold standard for medical-evidence synthesis methodology and the model for evidence-pyramid thinking generally. Read each arbiter's methodology page before relying on its ratings; their disagreements have reasons.

### Academic and scientific

Peer-reviewed journals at established venues are tier 1 for their domain. Predatory journal heuristics: titles of the form "International Journal of Multidisciplinary [Field]"; fees disclosed only after submission; editorial boards padded with names that do not respond to email; impact factors quoted from "Universal Impact Factor" or similar fake metrics rather than Journal Citation Reports; turnaround times under two weeks; spam solicitation emails to authors. Beall's original list went offline in 2017; the function is now carried by Cabells Predatory Reports (paywalled), the Stop Predatory Journals GitHub fork (free, community-maintained), and the DOAJ exclusion list. Verify unfamiliar journals against at least two of these before tier-1 treatment.

Preprints (arXiv, bioRxiv, medRxiv, SSRN) are useful primary sources but flag explicitly as "not peer-reviewed" in the wiki page; treat their conclusions as provisional. Conference proceedings rank by venue: NeurIPS, ICML, ICLR, ACL, EMNLP, SOSP, OSDI, USENIX Security, IEEE S&P, CRYPTO sit at tier 1; second-tier conferences and main-conference workshops at tier 2; generic "international conference on" venues at tier 3 or below pending the predatory check.

Stay current with Retraction Watch for high-profile retractions. For psychology (OSC 2015 — 36% replication), cancer biology (Errington et al. 2021 in eLife — ~46% replication across 50 attempts), nutrition, microbiome research, and social priming, apply replication-crisis flags: a single positive study from these subfields is tier 3 at best, awaiting independent replication or meta-analysis. Companion priors worth carrying: candidate-gene research and fMRI inference (Eklund, Nichols, Knutsson 2016) have similarly poor replication track records; treat new claims in any of these areas accordingly.

Statistical-method flags worth knowing on sight: p-values clustered just below 0.05 (likely p-hacked), no preregistration when the design implies one was possible, sample sizes calibrated for "minimum detectable effect" without a power analysis, post-hoc subgroup analyses presented as primary findings, garden-of-forking-paths analytical flexibility. None of these refute a paper individually; collectively they downgrade it.

### News

The most operationally important catalog. Outlets named explicitly so the wiki maintainer is not guessing.

- **Wire and agencies (highest reliability).** Associated Press, Reuters, Agence France-Presse, Bloomberg news desk. Wire copy is the substrate underneath most other reporting; cite it directly when possible.
- **Major newspapers with active corrections policy.** New York Times news desk, Washington Post news desk, Wall Street Journal news desk, Guardian, Financial Times, Economist, BBC News, NPR, PBS NewsHour, the Atlantic for long-form, the New Yorker for long-form.
- **Specialized authoritative.** ProPublica, KFF Health News, Stat News, Inside Climate News, Marshall Project, Texas Tribune, CalMatters, the Markup. Narrow scope, strong sourcing inside that scope.
- **Use with caution (mixed reporting and analysis).** Politico, Axios, Vox, Slate, the Hill, Business Insider news desk. Often correct on facts but the framing is the editorial product; quote facts, attribute analysis.
- **Cite only as evidence of itself (partisan or clickbait-prone).** HuffPost, Daily Caller, Salon, Daily Beast, Newsweek (post-2013 ownership), New York Post news desk. The claim becomes "the Post reported that…" not "it is the case that…".
- **Refuse as factual sources.** Daily Mail (Wikipedia community banned it as a source in 2017 after years of fabrication), Breitbart, OAN, Sputnik, RT, the Epoch Times and its outlets (NTD, the BL), InfoWars, the Gateway Pundit, ZeroHedge.

**News desk versus opinion section is non-negotiable.** Even tier-1 outlets run op-eds that are pure argument from the writer's worldview. Cite an op-ed as "Friedman argued in the Times that…" not "the Times reported that…". Cross the news/opinion line and the tier collapses to 4 regardless of the masthead. The same outlet's editorial board, op-ed columnists, and contributing essayists are all in the opinion category; only the news desk's bylined reporting (and the wire it picked up) is tier-1 reporting.

**Press releases as news are always a downgrade.** A press release reproduced verbatim, even by a tier-1 outlet, retains the tier of the originator (typically tier 4 for corporate, tier 2-3 for university PR offices, tier 1 only for primary government data). Look for the byline: "from staff reports" or "company release" is the tell. Run a verbatim sentence search; if the exact paragraph appears across many outlets in the same week with no original reporting added, every copy is the same press release.

**Anonymous sourcing.** Tier-1 outlets use anonymous sources when the source faces real consequences for going on the record; the standards (one source vs. multiple, the editor's awareness of identity, what category of person they are) are documented in the outlet's standards-and-ethics page. Anonymous-sourced reporting from a tier-1 outlet is treated as tier 2 until corroborated by an independent named source — regardless of the outlet's general reliability. The "outlet has good track record on anon sourcing" defense is not enough on its own. Specific known patterns: stories sourced to "a person familiar with the matter" inside a single company tend to be planted leaks serving someone's agenda; cross-reference against later filings or testimony.

### Technical and software

Official documentation maintained by the project is tier 1 for that project. Maintainer blogs and design documents are tier 1-2 depending on whether they're in-tree (e.g. a Postgres mailing list post by Tom Lane) or personal (a maintainer's Substack). Conference talks at USENIX, Strange Loop, !!Con, RubyConf, GopherCon, RustConf, DEFCON and Black Hat for security, Real World Crypto, sit at tier 2 with citation to the recording or proceedings. Stack Overflow accepted answers are tier 3 (verify against current docs). Random Medium and dev.to articles are tier 4 by default and rise only on the indie-elevation criteria in Part 6.

Recency matters more in this catalog than in any other. Flag posts older than three years for currency; a 2019 post about an actively-developed framework may be wrong by 2026 even if it was correct when written. The exception is foundational explanations of stable systems (the Unix process model, B-tree internals, TCP congestion control fundamentals); these age well and a 2003 paper on them is often still the best reference.

For language-and-runtime topics, prefer the official spec or reference implementation source code over any third-party explanation. The CPython source, the V8 source, the Go runtime source, the Rust reference, the ECMAScript specification — these are primary documents, and skilled engineers learn to read them directly. A blog post explaining what the source does is tier 2 at best; the source is tier 1.

### Legal

Primary law is tier 1: statutes, regulations, court opinions, executive orders, treaty texts. Peer-reviewed law reviews are tier 2 (the field's quirk that students edit them is well-known but they remain the reference layer). Treatises and hornbooks (Wright & Miller on federal practice, Corbin and Williston on contracts, LaFave on criminal procedure, Nimmer on copyright, Collier on bankruptcy, Moore on federal practice) are tier 1-2 within their subject. Restatements of the Law from the American Law Institute are tier 1 for restated common-law doctrine. Legal journalism (Law360, Reuters Legal, Bloomberg Law, SCOTUSblog, Volokh Conspiracy for academic-adjacent commentary, Above the Law for industry color) is tier 2-3.

Always tag jurisdiction; a New York Court of Appeals ruling is not authority in California, a US Supreme Court ruling is not authority in the UK, an EU directive applies differently after national-law transposition than the directive text alone implies. For US federal law, also tag circuit; the Ninth Circuit and the Fifth Circuit produce contradictory holdings on a regular basis and a "federal court ruled" claim without circuit attribution is half a claim.

Distinguish holdings from dicta. A ruling's holding is binding precedent within the jurisdiction; the surrounding discussion (dicta) is persuasive at most. Casebooks and skilled summaries identify which sentences in an opinion carry the holding; less skilled summaries cite the most quotable line whether or not it controls.

### Medical

The evidence pyramid for clinical claims, top to bottom:

- Cochrane systematic reviews and meta-analyses with preregistered protocols.
- Other systematic reviews and meta-analyses.
- Major-journal randomized controlled trials (NEJM, Lancet, JAMA, BMJ, Annals of Internal Medicine) for the specific intervention they tested.
- Cohort and case-control observational studies, with effect-size and confounding caveats.
- Cross-sectional studies.
- Case series and case reports.
- Mechanistic reasoning and animal studies (useful for hypothesis generation, not for clinical claims).
- Expert opinion without underlying evidence.

Press releases from pharma and device companies are refused as factual sources for efficacy or safety claims; use only as evidence of what the company stated for the record. Preprints flagged as non-peer-reviewed exactly as in the academic catalog. Be aware that in medicine, peer review caught spectacular fraud only after extensive harm in cases like Wakefield's MMR paper (Lancet, retracted 2010, twelve years after publication) and the Surgisphere COVID-hydroxychloroquine analysis (Lancet and NEJM, retracted 2020, weeks after publication). Peer review is a filter, not a guarantee.

Industry-funded studies of industry products show systematic effect-size inflation and selective publication. The evidence base on this pattern is itself robust (Lundh et al., Cochrane Methodology Reviews); discount industry-funded efficacy claims by one tier even from tier-1 venues, and look explicitly for independent replication.

### Historical

Primary sources are tier 1: archival documents, contemporaneous letters, official records, oral history transcripts, photographs, audio, period newspapers used as primary evidence (not as analysis). Peer-reviewed monographs from university presses are tier 1-2. Popular history written by trained historians with full citations is tier 2. Popular history without citations downgrades to tier 3. Documentaries are tier 3 unless the talking heads are themselves citable experts; cite the underlying scholarship, not the documentary.

Period sources require period-context interpretation. A 1850s newspaper's description of a battle is a primary source for what the paper said; whether what the paper said happened actually happened is a secondary question that needs cross-checking against other contemporaneous accounts. A diary entry is a primary source for what the diarist believed; whether they were right is a separate analysis. The conflation of "primary source" with "true source" is the most common error in popular historical writing.

### Government and policy

Primary statutes, court rulings, agency rulemaking, and official statistical releases (BLS, BEA, Census, Eurostat, ONS, OECD raw data) are tier 1. Inspector General reports, CBO and GAO analyses, Congressional Research Service reports are tier 1-2 (designed to be nonpartisan, generally are). Advocacy "research" — reports from organizations with a policy position — always tag the funder, treat as tier 3-4 for facts and tier 4 for policy conclusions.

Beware "official statistics" sourced from agencies in autocracies that fail independent verification: GDP figures from regimes that imprison auditors, COVID death counts from countries that prosecuted reporting doctors. Tier 4 with explicit caveat regardless of nominal "official" status. Conversely, US government statistical releases (BLS, BEA, NCHS) are tier 1 substrate that almost everything else in their domain ultimately cites; learn to pull them directly rather than reading them through a journalism layer that may have introduced errors.

### Think tanks

Always tag funder and political lean before citing. Treat as advocacy-with-research-veneer absent independent verification. Brookings, AEI, Heritage, Center for American Progress, Cato, RAND, Hoover, Urban Institute, Mercatus, Roosevelt Institute, EPI, MacroPolicy Perspectives — these do not share an epistemic baseline. RAND does federal contract research with peer review processes; the Heritage Foundation publishes the Mandate for Leadership. Both are "think tanks." The category does not tell you what tier to use; the methodology does.

For specific reports, ask: was the data made available for replication? Were the methods documented well enough to reproduce? Did the publication go through external review? Are the cited sources independent or are they all from organizations with the same policy alignment? "Think tank report" is a packaging format; what's inside the package ranges from rigorous quantitative analysis to position papers with footnotes.

### Reference works and encyclopedias

The Stanford Encyclopedia of Philosophy is an outlier among encyclopedias: invited expert authors, peer review, signed entries with revision history. Tier 1-2 for philosophy claims within its scope. The Encyclopedia of Mathematics, the Plato Encyclopedia, MathWorld, the Internet Encyclopedia of Philosophy, the Online Etymology Dictionary, the Stanford Encyclopedia of the History of Science fill similar niches. Most other named encyclopedias (Britannica, World Book) are competent tertiary sources useful for orientation but not for citation in a wiki that itself wants to be tertiary; cite their underlying references.

Domain handbooks (the Handbook of Theoretical Computer Science, the Handbook of Mathematical Functions, the Merck Manual, the CRC Handbook of Chemistry and Physics, the various Springer handbooks) are tier 1-2 for their fields. Edition matters; the 1980 edition is wrong about a lot the current edition gets right.

## Part 3 — Anti-slop heuristics

The signals below are calibrated as of May 2026. AI-generated content production is actively worsening across the open web; calibrate weights upward over time.

The signal classes below overlap. A piece can be AI-generated SEO bait by a bad-faith actor; a piece can be human-written but indistinguishable from AI output because the human was using AI-style scaffolding; a piece can be human-written, well-intentioned, and still hit slop tells because the writer learned to write from reading slop. Apply the heuristics as filters, not as verdicts. A single signal is suspicion; three or more is rejection unless the source clears strong positive checks elsewhere.

### AI slop signals

- Hallucinated citations: the cite looks plausible (real journal name, real-sounding author, plausible year) but the paper does not exist or does not say what's being claimed. Verify by following the link and reading the abstract.
- Generic encyclopedic tone with zero domain specifics. The piece could be about any of five topics with find-and-replace.
- Suspiciously perfect symmetric structure: four sections of exactly three bullets each, each bullet of similar length.
- Hedge-stacking phrases: "it's important to note that…", "it's worth mentioning that…", "it goes without saying that…", "as we've seen…".
- AI-vocabulary tells: delve, tapestry, navigate (used metaphorically), in the realm of, multifaceted, intricate, nuanced (used as filler rather than load-bearing), bustling, vibrant, landscape (metaphorical), embark, journey (metaphorical), unleash, realm.
- Em-dash overuse with no semantic load (em-dashes interrupting clauses where commas or periods would do, three or more per paragraph).
- No concrete numbers, no dates, no place names, no named individuals. Pure abstraction.
- Suspiciously consistent rule-of-three constructions throughout (every sentence "X, Y, and Z").
- Hedged confidence on everything: "could be considered", "may be viewed as", "is often regarded as".
- Lists where every item begins with the same part-of-speech in the same form.

### SEO slop signals

- Title patterns: "X: Everything You Need to Know", "Top 10 X for 2026", "The Ultimate Guide to X", "X Explained: A Beginner's Guide".
- Schema.org markup spam (FAQPage and HowTo schemas wrapping content that is neither).
- Content gates, autoplay video on a text article, popups demanding email after three seconds.
- Content-farm fingerprint: paste a verbatim sentence into a search engine and find the same article on a dozen domains with different bylines.
- Affiliate-link density above one link per hundred words.
- Domain registered in the last twelve months (check whois) with no editorial team page, no about page, no named individuals.
- Autogenerated bylines: no photos, generic names ("Sarah Johnson", "Mike Davis"), no other publications when searched.
- Inverted-pyramid violation: opens with "What is X? X is the practice of…" then 800 words of unrelated padding to chase a Google snippet.

### Bad-faith signals

- Selective quotation: a quote ends mid-clause or mid-sentence and the cut changes the meaning. Find the original.
- Straw-man framing: opposition position presented in a form no actual proponent would recognize.
- Motivated reasoning: the conclusion is stated, then evidence is presented in an order that only makes sense if the conclusion was the starting point.
- Undisclosed sponsorship or affiliations. Author serves on the board of the company being praised; not mentioned.
- Advocacy organization presented as a research organization. The org has a policy position in its mission statement and a "research" label on its publications.
- Source laundering: a claim originates in a low-tier source, gets relayed up to a higher-tier source which strips attribution, eventually appears in a tier-1 outlet citing the tier-2 outlet that cited the tier-3 outlet that cited the original. Trace the chain; the claim has the tier of the originator.
- Cherry-picking: a single supportive RCT is cited while a contradicting meta-analysis goes unmentioned. Search the topic; if the body of evidence is mixed, "the body of evidence is mixed" is the honest claim.

### Astroturf and disinformation signals

- Coordinated message timing: identical talking points appearing across nominally independent outlets within hours.
- Suspiciously fresh "grassroots" sites (recent registration, no archive depth, professional design budget that grassroots organizations don't have).
- Foreign-influence patterns: translation-quality artifacts (article-dropping, idiom failures, US-English-with-British-spellings inconsistency), named-entity tells, US-English typo patterns that don't match the claimed authorship.
- Known disinfo-network domains: cross-reference against Stanford Internet Observatory disclosures, Atlantic Council DFRLab reports, EU DisinfoLab, Graphika network maps. The specific domain list rotates; the methodology of checking does not.

## Part 4 — Cross-source verification rules

The rules below apply once individual sources have been tiered. They govern what combinations of sources are sufficient to support a wiki claim of given weight.

A load-bearing claim backed by a tier-3 source or worse requires corroboration from an independent tier-2 or tier-1 source, or refuse the claim. "Load-bearing" means: removing the claim would change a wiki page's conclusion or a downstream reader's decision.

A contested claim — one where the topic is genuinely disputed among credible experts — requires N≥2 independent sources representing OPPOSING perspectives, both at tier 2 or better. Mark the wiki page with a `> [!contested]` callout; the lint protocol will surface it.

Pages backed by a single source get `single-source: true` in frontmatter so the lint protocol can find them. This is not a defect by itself; some primary-source pages are legitimately single-sourced. It is a flag for review.

**Source independence test.** Two sources are independent only if they did not draw the claim from the same underlying source. Two newspapers running the same wire story count as one source. Two studies from the same lab using the same dataset count as one source. Two blog posts citing each other count as one source plus a citation cycle. Trace the chain back to the originator before counting.

**Primary research versus secondary reporting.** For science claims, distinguish the paper from the press release from the news article from the social-media summary. The paper is the source. If the only thing reachable is the press release, defer the claim until the paper itself is locatable; press releases routinely overstate findings the paper does not support.

**Triangulation when sources disagree.** Two independent tier-1 sources making opposing claims is not a tie to be split down the middle; it is a problem requiring resolution. Read the actual underlying evidence each cites, identify whether the disagreement is about facts or about interpretation, and write the wiki page to reflect the disagreement honestly. "Source A claims X based on dataset D1; source B claims not-X based on dataset D2; the datasets differ in [specific way]" is the model. False balance — treating fringe and mainstream claims as equivalent because each has a source — is the failure mode at the other end from credentialism.

**Time decay of sources.** A claim that was tier-1-supported in 2010 may be tier-3-supported in 2026 if the evidence base has shifted. Re-verification on revisit is a real obligation; the citation is not permanent. The wiki's `updated` frontmatter field is the audit trail for when a page was last re-checked against its sources.

**Tier mismatch within a single page.** A page may legitimately mix tier-1 facts with tier-3 interpretation. The `source-tier` frontmatter field records the lowest tier among load-bearing claims; readers needing higher confidence can scan for higher-tier-only pages via Dataview queries. The protocol-lint reference explains the lint behavior triggered by source-tier values, and the protocol-grow reference describes when a page should be rewritten to drop or replace its tier-3 claims.

## Part 5 — Operational checklist

Use this checklist whenever a source is being considered for citation in a wiki page. Two passes: classify the source by type, then apply per-source adjustments. The checklist is short on purpose; the framework's depth is in Parts 1-4 and 6, and the checklist is the runtime UI on top of that depth.

Copy this block into a response when accepting or rejecting a source.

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

### Worked examples

**Example 1: blog post on a Linux kernel scheduler quirk.**

- Pass 1: personal blog. Baseline tier 4.
- Pass 2: post is 4,000 words with bisect output, ftrace excerpts, links to the LKML thread where the issue was diagnosed. Author has 200+ posts on kernel internals over 12 years, is named in two LWN articles, has commits in the kernel tree. Cited from a Stack Overflow answer that itself is the canonical answer on the topic. No slop signals.
- Final tier 1 for this specific scheduler quirk. Author's general standing also good but irrelevant — what matters is the per-claim depth.
- Result: ACCEPT (tier 1).

**Example 2: peer-reviewed paper in a journal listed on Cabells Predatory Reports and Stop Predatory Journals.**

- Pass 1: peer-reviewed paper. Baseline tier 1.
- Pass 2: journal title matches the "International Journal of Multidisciplinary [Field]" pattern. Listed on Cabells Predatory Reports. Editorial board members include researchers who, when contacted by other authors, denied any knowledge of the journal. Article has fourteen authors for an eight-page paper, several with no apparent connection to the methods used.
- Final tier 4 — cite only as evidence that the claim was made in a venue with this profile.
- Result: ACCEPT-WITH-FLAG (predatory venue, gift-authorship pattern).

**Example 3: viral Twitter/X thread by a credentialed researcher about a new study.**

- Pass 1: social media thread. Baseline tier 4.
- Pass 2: author is the senior author on the cited paper. Thread summarizes the paper's methods and findings concisely, links to the open-access PDF, addresses several criticisms in the replies. The thread is not the source — the paper is. Cite the paper at the paper's tier (likely 1 or 2 depending on venue and replication status); treat the thread as a useful pointer, not as the citation.
- Result: REJECT as primary citation; ACCEPT the underlying paper at its own tier.

## Part 6 — Indie / long-tail authoritative content

The rest of the framework concerns categories of source that institutions vouch for. This part concerns the categories no institution vouches for that nonetheless contain the deepest available work on a long tail of topics.

This section is the differentiator. Naive source-quality systems reject everything outside a credentialed-institution allowlist and miss the actual best source on most narrow topics. Wikipedia's no-self-published-sources rule is famously the wrong default for the long tail; the wiki you are building must not repeat that mistake.

**The asymmetry framing.** The world's best source on a narrow topic is, more often than not, a single obsessive's blog, a GitHub issue thread, a kernel mailing list post, an `r/AskHistorians` answer, a 2008 phpBB thread that solved a problem nobody else has written about since, or a Usenet archive someone scraped from Google Groups before it broke. The credentialed reference works treat these topics as too niche to cover. The indie writer treats the topic as their entire focus for a decade. Tier the work, not the medium.

### Universal positive expertise signals

- Substantive concrete specifics — code, data, primary measurements, named edge cases, exact version numbers.
- Domain jargon used correctly without over-explaining for SEO discoverability.
- Self-corrections and updates over time: a changelog at the bottom, errata sections, retraction notes, "I was wrong about X — here's what I missed".
- Hedging where genuinely uncertain; confidence only where supported by evidence the author actually has.
- Engages substantively with criticism in comments, replies, follow-up posts — and updates the original when criticism is correct.
- The "took fifty hours to figure out" smell: the content could not have been written without doing the thing being described.
- Idiosyncratic voice: actual personality, opinions, asides, humor that isn't engagement-optimized.
- Cites primary sources directly, not aggregator chains.
- Off the beaten path: often Google page 4 or later, slow site, old domain, no analytics or minimal analytics.
- Author admits "I don't know" where they don't, and points to who might.

### Universal positive author signals

- Identifiable individual with a verifiable history in the domain (not a pseudonym with no track record, unless the pseudonym itself has a track record like Scott Alexander pre-Substack or Patio11 across two decades of writing).
- Citation-graph evidence: cited by Wikipedia, by published papers, by official documentation, by other recognized experts.
- Long history: ten or more years of consistent voice, confirmable via Wayback Machine. The Wayback check is cheap and catches the worst content-farm impersonations immediately.
- Day-job, open-source contributions, academic affiliation, or community recognition in the same domain.
- About page reveals concrete prior work — projects, papers, jobs, talks — not generic bio language.
- Peer-recognizable: other domain experts cite them, link to them, or argue with them in good faith.

### Per-platform pattern guides

**Personal blogs and Substacks.** Long-tail topical focus rather than general-interest. Custom or older domain (own-name.com, gwern.net, danluu.com, jvns.ca, fabiensanglard.net, dynomight.net). Simple design, low ad density, no popup garbage. Often a Patreon or Ko-fi rather than ads. Internal cross-linking to the author's own deep back catalog. Comments section where the author actually responds and admits mistakes. Errata or "updates" section at the bottom of older posts. Exemplars to keep in mind: gwern.net (anything Gwern Branwen writes about anything), Dan Luu on systems and engineering management, Julia Evans on Linux internals and debugging, Fabien Sanglard on game-engine source-code archaeology, dynomight on statistics and rationality, Bartosz Ciechanowski on physics-and-engineering interactives, Lilian Weng on ML, Eli Bendersky on programming languages and tooling, Russ Cox on Go internals and software supply chain. The Substack-era equivalents include Construction Physics on building and infrastructure, Acquired on company histories (podcast with detailed show notes), Astral Codex Ten on broad rationality, Matt Levine's Money Stuff (Bloomberg) on finance.

**GitHub issues and PRs.** Comments by maintainers carry weight independent of the surrounding thread. References to specific commits, RFCs, prior issues. Long substantive design discussions are tier 2 for the project's behavior. An issue linked from the official changelog or docs becomes canonical. The PR that closed an issue, especially one that introduced or removed the discussed behavior, is a primary source for that behavior.

**Mailing lists.** LKML (Linux kernel), IETF working groups, postgres-hackers, ietf-tls, oss-security, debian-devel, various GNU project lists, the WHATWG and W3C public lists for web standards, the LLVM and GCC dev lists for compiler internals. A recurring contributor with an identifiable history (the Tom Lanes, Linus Torvaldses, Stephen Farrells, Eric Rescorlas, Andrew Mortons, Greg Kroah-Hartmans of their respective worlds) is tier 1 for their domain. Quoted RFC or specification language carries that document's tier. A thread that leads to a merged patch or a published RFC becomes the design history and is canonical. The list archives at lore.kernel.org, marc.info, and the various IETF datatracker pages are stable enough to cite directly; archive.org is the fallback.

**Reddit.** Subreddit moderation policy is the dominant signal. r/AskHistorians enforces a sources-required rule and is moderated heavily; top-voted answers there approach tier 2 for historical claims within their scope. r/AskScience, r/AskPhysics, r/badhistory, r/AskAcademia, r/AskPhilosophy, r/changemyview have similar moderation profiles though varying domain rigor. Verified flair (where mods confirmed credentials) indicates peer recognition within that subreddit. Account history showing sustained domain focus is the secondary check. Substantial answers with citations and engagement from other recognized experts are the tell. Refuse unmoderated subreddits as factual sources; treat them only as primary evidence of "this is what people in this community said". The flair rule is asymmetric: a flaired user posting in their domain is a tier-elevator; the same user posting outside their flair area is a regular Reddit user. Many AskHistorians answers later get republished as freelance journalism or expanded into book chapters; the comment URL stays stable while the content gets second lives, which is a useful signal that the original answer was good.

**Stack Exchange.** The highest-voted answer is usually adequate. The most useful answer is often a lower-voted detailed one by a user with very high reputation in the relevant tag. Site reputation matters: math.stackexchange.com, cs.stackexchange.com, tex.stackexchange.com, crypto.stackexchange.com, stats.stackexchange.com (Cross Validated), english.stackexchange.com, mathoverflow.net, and history.stackexchange.com skew expert; the main Stack Overflow is mixed. Quora has degraded sharply since the early years and is mostly slop now; treat as tier 4 by default. When citing a Stack Exchange answer, link the answer (the URL with `/a/<id>`) rather than the question; otherwise the citation breaks if the accepted answer changes.

**Old forums, phpBB, Usenet.** Often the only place the canonical solution to a niche problem was written. Pre-SEO internet was qualitatively higher signal-to-noise per kilobyte because writing a forum post was not a path to revenue. Cross-reference with the citation graph: if a 2003 forum post is the cited source for a current Wikipedia article, the forum post is tier 1-2 for that claim. Web archives (archive.org) often hold these when the original site is dead. Specific archives worth knowing: the Internet Archive's general collection, the Google Groups Usenet archive (now read-only and partially broken but partially indexed), the various phpBB software-community archives that survived their original sites, and the academic-mailing-list archives at marc.info and gmane (when accessible).

**Specialized question-and-answer communities.** Beyond Stack Exchange and Reddit, niche Q&A communities exist for specific fields and often hold the answers nowhere else has: ResearchGate Q&A for academics (mixed quality but the threads with named senior authors are useful), MetaFilter's AskMe subforum for general curated Q&A, the various subject-specific Discourse instances run by software projects, librarian-staffed reference services (Internet Public Library archive, the Library of Congress "Ask a Librarian" service for primary historical questions). Tier these by the same author-and-content checks as any other source.

**Hacker News and Lobsters.** Comments by named domain experts are often identifiable — many regulars comment under their real name and link their site. Avoid treating the top-of-thread comment as authoritative; it tends to be the first reasonable take, not the deepest. The mid-thread "actually I work on this and the situation is more complicated…" reply is often where the real information lives. Lobsters has a smaller, more technical commentariat than HN with a higher base rate of expertise. The comment author's profile (years on the site, prior comments in the same domain, linked employer or projects) is the credibility signal; HN's comment-by-comment culture means a 200-point comment by a no-name account is often less reliable than a 5-point reply from someone who has commented in the same area for a decade.

**Discord, Slack, IRC.** Mostly unsearchable from outside, which is the major problem. When a discussion is linked or archived, weight by who said it. Some specific OSS-project Discords and IRC channels (the Rust project, various Postgres channels, Matrix's own Matrix room) are where maintainers debug live and answer questions; those answers are tier 1-2 for the project's behavior when attributable. The hard part is the citation: a Discord message has a permalink within Discord but is invisible to anyone not in the server. Acceptable practice for the wiki: quote the message verbatim, attribute by handle, note the channel and approximate date. If the answer subsequently makes it into project documentation or a GitHub issue, switch the citation to the durable form.

**YouTube and podcasts.** Long-form interviews with domain experts function as primary sources for what the expert thinks. Treat host-only takes as commentary. Verbatim expert statements are primary; cite with timestamp. Conference talk recordings often replace a missing paper or chapter; cite the talk and the speaker, not the channel that hosted it. Educational technical channels with track records (3Blue1Brown for math intuition, Computerphile and Numberphile for explainers, the Casey Muratori archive for systems programming, Andrej Karpathy's Zero-to-Hero series for ML) are tier 2 for the topic they're covering; treat the host's identity as part of the citation.

**Wikipedia itself.** Wikipedia is a tertiary source. The wiki you are building is also tertiary. Tertiary citing tertiary is the failure mode the entire framework exists to prevent. Use Wikipedia for orientation — the article's references section is often the best survey of what to actually read — but cite the references, not the Wikipedia page. The exception: when the claim is "Wikipedia describes X as Y" (i.e. the Wikipedia article itself is the subject), the article is a primary source for that meta-claim.

### The "obsessive expert" archetype

A real category of person, not a romanticized fiction. Often a technical practitioner, a hobbyist who has devoted thousands of hours to one narrow subject, a niche researcher whose academic output is the formal version of the deeper informal writing on their own site. They optimize for being right rather than for traffic. They often have day jobs in the field — engineers, librarians, restoration specialists, professors, currency designers, organ tuners, lock-sport hobbyists, amateur astronomers, retired military analysts. Sometimes the day job is unrelated and the obsession is recreational; the obsession is what produces the work. They are the only person who really knows how some specific thing works because no one else cared enough to find out. These are exactly the sources to elevate.

The obsessive expert tends to leave a recognizable trail: a personal site that has existed for ten or fifteen years; a back catalog of fifty to several hundred posts on the same narrow set of topics; a tone that assumes the reader is also interested rather than needing to be hooked; an absence of growth tactics (no email-capture popup, no "subscribe" wall, no engagement-bait headlines). When you find one, read the about page and the archive index, not just the post that led you there; the deeper context tells you whether to treat the site as canonical for its subject.

### The citation-graph elevator

The most important single rule in this section. If a non-credentialed source is cited by Wikipedia, by published papers, by official documentation, or by other recognized experts in the field, that's a strong tier-elevator. The reasoning rule, applied verbatim:

> If this source is the only place that explains X with this depth and concreteness, AND it shows expert-tells, AND it's cited by other sources I trust, treat it as authoritative for X.

The scope of authority is the topic the source covers in depth, not the author's general standing. A blog post that is the canonical source on one particular bug in one particular Linux kernel version is tier 1 for that bug; the same author writing about politics on the same blog is whatever generic-blog tier the rest of the framework assigns.

### Anti-pattern flag: popular ≠ authoritative

High traffic is not a quality signal and is often inversely correlated with depth. The best source on a narrow topic might have two hundred regular readers and one deep comment thread per year. Conversely, a polished site at the top of Google search results is frequently a content-farm rewrite of someone else's earlier obscure post — source-laundering in the indie space. Search a verbatim sentence from the polished version; if older posts elsewhere predate it with similar phrasing, the older post is the source and the polished version is downstream.

### Anti-pattern flag: prestige ≠ depth

A related failure mode: assuming a source is authoritative because it appears in a prestigious venue when the venue's prestige attaches to other categories of work. A New Yorker profile of a scientist is well-edited prose; it is not a peer-reviewed account of the scientist's research. A New York Times obituary of an academic is not a citation for the academic's contributions. The genre matters; prestige is genre-specific. The most common version of this error is treating popular books on technical subjects as authoritative because the author has academic credentials, when the book itself was edited for general audience and contains compressions and simplifications the author would never publish in a journal.

### Common false negatives

The framework will reject some sources that turn out to be authoritative. Common patterns where the wiki maintainer should override a default rejection:

- The author has switched names (married, professional pseudonym, gender transition); their pre-name-change body of work is a valid track record but doesn't appear in a casual search.
- The site moved to a new domain in the last year and the new domain has no track record yet; check the Wayback Machine for the old domain's history under the same author.
- The author is a non-English-language expert whose English-language writing is a small slice of their total output; check their primary-language work and citation graph there.
- The platform is itself new (a recently-launched newsletter, a new researcher group blog) but the contributors carry track records from elsewhere; tier the contributors, not the platform.
- The work is in a format the framework's defaults underweight (an interactive simulation, a video essay with detailed show notes, a Twitter thread that became a paper); use the framework on whatever the durable form ends up being.

The reverse error — accepting sources the framework would have caught — tends to be more costly than the false-negative error of rejecting good sources, because rejected sources can be re-examined while accepted bad sources poison the wiki's downstream claims. When in genuine doubt, default toward rejection plus a flag for re-evaluation, not toward acceptance plus a vague disclaimer.

### When the indie source disappears

A real risk specific to long-tail content: the obscure-but-authoritative source goes offline. The personal blog stops paying for hosting, the forum is acquired and shuttered, the Twitter account is deleted, the Substack is migrated and the URL structure changes. Wiki pages citing dead links become unverifiable.

Mitigations baked into the wiki workflow:

- At ingest time, capture a Wayback Machine snapshot of every cited URL (use `https://web.archive.org/save/<url>` or the Save Page Now API). Record the snapshot URL alongside the original in the raw note.
- For substantial sources (multi-thousand-word posts, design documents, mailing-list threads), also save a local archived copy in `raw/` with the original metadata preserved.
- Periodically (the lint protocol's recommended cadence is quarterly) run a link-rot check across all citations and flag dead links for replacement.
- When a cited source disappears entirely with no archive available, the page citing it gains `single-source: true` and `evidence-quality: weak` until the claim can be re-sourced or the page rewritten around what evidence remains.

## Generating the per-wiki source-quality.md

When the skill generates `<wiki>/protocols/source-quality.md`, it specializes this playbook for the chosen domain. The recipe:

1. **Domain-specific policy section AT THE TOP.** Inject the user's allowlist, denylist, verification threshold, and epistemic flags collected at interview step 5. Header: "Domain-specific policy for `<domain>`". Substitute the domain name everywhere this file says `<domain>`. The policy section is what makes a per-wiki file actually per-wiki; without it, all wikis would have identical source-quality protocols and no advantage from the interview at all.

2. **Copy verbatim.** Parts 4 (cross-source verification rules), 5 (operational checklist), and 6 (indie / long-tail authoritative content). These are universal; every wiki uses them as-written. The indie-elevation framework in particular is the wyndam differentiator and must not be summarized or trimmed in the per-wiki file; the long-tail content question arises in every domain.

3. **From Part 2, copy only the catalogs relevant to the chosen page-type pack.** The mapping:

   - `ml-research` → academic + technical
   - `software-engineering` → technical
   - `legal` → legal + government
   - `medical` → medical
   - `history` → historical
   - `philosophy` → academic + historical
   - `security` → technical + government
   - `general-research` → all eight catalogs (fallback)

   When the user's domain spans multiple packs (an "ML systems" wiki crossing `ml-research` and `software-engineering`), copy the union of relevant catalogs. When in doubt about a borderline catalog, copy it; under-inclusion forces the wiki maintainer to come back to the master playbook for missing categories, and failure to remember the master exists is the realistic risk.

4. **From Part 3, always copy the AI-slop and bad-faith subsections** (universally relevant to any domain that ingests web content). Copy the SEO-slop subsection when the domain involves consumer-facing topics. Copy the astroturf and disinformation subsections only when the domain involves news, politics, or contemporary history; they are noise weight in a pure technical wiki and reduce the file's signal-to-length ratio.

5. **Always copy the tiering model and Part 1** (universal framework). These define the vocabulary the rest of the file uses; without them the catalogs are unanchored. The five-tier scheme and the primary/secondary/tertiary distinction must be present in every per-wiki file because every later instruction references them.

6. **Cite the master.** End the generated file with: "This file is a per-domain specialization of `references/source-discrimination.md` in the wyndam plugin. For categories not covered here, fall back to the master playbook."

The generated file is the operating policy the wiki will live by. Keep it as long as needed and no longer; the master playbook stays available for cases the specialization did not anticipate.

### After generation

Two things the skill does after the per-wiki file is written:

- Surface the file to the user with: "I've drafted `protocols/source-quality.md` based on your interview answers. Read it now; this is the policy your wiki will be linted against, and a misalignment between this file and how you actually want to handle sources will compound over time." A two-minute review at generation time saves a lot of cleanup later.
- Reference the file from the wiki's `CLAUDE.md` as the binding source policy. The protocol-lint and protocol-ingest references depend on this pointer existing.

If the user later wants to revise their source policy, the change is made to `protocols/source-quality.md` directly; this master file is not the place for per-wiki settings. The master is read-only from the wiki's perspective.

### Tradeoffs the assembly recipe makes

The recipe optimizes for two things in tension. First, the per-wiki file should be short enough that the user actually reads it; a 600-line policy document gets skimmed at best. Second, the file should be self-contained enough that the wiki can be linted against it without the master playbook in scope; cross-references to the master are acceptable but should not be load-bearing for any common operation.

The compromise: copy the universally load-bearing sections (Parts 1, 4, 5, 6) verbatim, copy only the directly relevant catalogs from Part 2, copy only the directly relevant slop subsections from Part 3, and link the master for everything else. The resulting length is stated once, as the `assembled length:` line in step 7 of the assembly recipe in `protocol-source-quality.md` — deliberately not restated here, because when this file and that one each carried their own number they disagreed, and the file generated at a length neither of them named.

When in doubt about whether a section is load-bearing for a given domain, ask: would the wiki's lint protocol need this rule to make a decision? If yes, copy it. If the rule only matters for edge cases the maintainer can resolve by reading the master, link out.
