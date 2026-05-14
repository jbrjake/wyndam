## Contents

- How to use this file
- Pack: ml-research
- Pack: software-engineering
- Pack: legal
- Pack: medical
- Pack: history
- Pack: philosophy
- Pack: security
- Pack: general-research

## How to use this file

The skill matches the user's stated domain (collected at interview step 3) against each pack's trigger phrases by simple substring/keyword search, then presents the best-matching pack as a starting taxonomy. The user accepts the pack as-is, customizes individual page types, or declines in favor of a free-form taxonomy they describe themselves. If no pack matches, the skill falls back to `general-research`. Whichever pack is chosen, its page-types table is copied into the generated wiki's `protocols/page-types.md`, and its raw-source list seeds `protocols/source-quality.md`.

**When two or more packs match:** count the trigger phrases that hit. Pack with the most hits wins. On a true tie, surface the ambiguity to the user with `AskUserQuestion` listing the matching packs side-by-side. Never silently pick.

### Pack: ml-research

Tracks papers, the people who write them, and the codebases that make their results reproducible. Use for any ML or AI research wiki.

**Trigger phrases**

- machine learning, ML, AI, deep learning, neural networks
- arxiv, papers, research papers
- LLM, transformer, model, training
- benchmark, dataset, leaderboard

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| paper | one published or preprint paper | `arxiv-id`, `authors`, `year`, `venue`, `tldr`, `tasks`, `datasets`, `code-link` | authors as `[[<Last>, <First Initial>]]`, datasets as `[[Dataset: <name>]]`, methods as `[[<Technique>]]` |
| concept | a recurring idea or method (attention, RLHF, mixture-of-experts) | `aliases`, `first-introduced-by`, `related-techniques`, `status` | back-link to introducing paper as `[[<paper-title>]]`, related concepts in body and `see-also` |
| person | researcher or practitioner | `affiliation`, `homepage`, `google-scholar`, `active-areas`, `notable-works` | papers as `[[<paper-title>]]`, organizations as `[[Org: <name>]]` |
| codebase | a public repo or framework | `repo-url`, `language`, `license`, `maintainers`, `paper-of-record`, `last-checked` | back-link to paper-of-record, link maintainers to person pages |
| dataset | a benchmark or training corpus | `name`, `domain`, `size`, `license`, `download-url`, `papers-using` | each entry in `papers-using` as `[[<paper-title>]]` |
| technique | an algorithm or training trick | `family`, `introduced-in`, `complexity`, `typical-use` | introducing paper as `[[<paper-title>]]`, related techniques as `[[<Technique>]]` |
| benchmark | an eval suite or leaderboard | `tasks`, `metric`, `current-sota`, `dataset`, `leaderboard-url` | dataset as `[[Dataset: <name>]]`, sota paper as `[[<paper-title>]]` |
| organization | a lab, company, or consortium | `kind` (academic / industry / nonprofit), `country`, `homepage`, `notable-people` | people as `[[<Last>, <First Initial>]]` |

**Suggested raw-source types**

- arxiv preprints (PDF + abstract page)
- conference proceedings papers (NeurIPS, ICML, ICLR, ACL, etc.)
- GitHub repositories (README + code)
- author blog posts and lab announcements
- Twitter / X threads from primary authors
- talk recordings (YouTube, conference videos) with transcript

**Pre-baked canonical-vocabulary suggestions**

- model — a trained network (prefer over "AI" or "system" when referring to a specific artifact)
- training — the optimization phase (vs. inference, fine-tuning, pre-training)
- benchmark — a fixed eval suite with a published metric
- dataset — a corpus used for training or evaluation, identified by name
- SOTA — current best published score on a benchmark; always paired with the paper claiming it
- ablation — a controlled experiment removing one component
- baseline — the comparison method against which a new technique is measured
- compute — quantified training cost (GPU-hours, FLOPs); never "resources"

### Pack: software-engineering

Covers libraries, languages, runtimes, RFCs, and the design patterns (and anti-patterns) that show up across them. Aimed at engineering knowledge bases.

**Trigger phrases**

- software, engineering, programming, code
- library, framework, runtime, language
- design patterns, architecture
- API, RFC, standard, specification

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| library | a reusable package or module | `name`, `language`, `version-tracked`, `repo-url`, `license`, `maintainers`, `last-checked` | language as `[[<Language>]]`, related libraries as `[[<Library>]]` |
| pattern | a reusable design solution | `aliases`, `category` (creational / structural / behavioral / concurrency), `applicability`, `consequences`, `example-libraries` | example libraries as `[[<Library>]]`, related patterns and anti-patterns in `see-also` |
| anti-pattern | a recurring mistake | `aliases`, `symptom`, `root-cause`, `refactor-to` | `refactor-to` links to a `[[<Pattern>]]` page |
| rfc-or-standard | a published spec (RFC, ECMA, ISO) | `id`, `title`, `published`, `status`, `supersedes`, `superseded-by`, `url` | supersedes / superseded-by as `[[RFC <number>]]` |
| language | a programming language | `paradigm`, `first-released`, `current-version`, `governance`, `runtime` | runtime as `[[<Runtime>]]`, notable libraries as `[[<Library>]]` |
| runtime | a VM, interpreter, or platform | `language`, `current-version`, `vendor`, `license`, `gc-strategy` | language as `[[<Language>]]` |
| performance-technique | a measured optimization tactic | `applies-to`, `tradeoff`, `measured-by`, `source-benchmark` | applies-to as `[[<Library>]]` or `[[<Runtime>]]`, source benchmark as `[[raw/<filename>]]` |

**Suggested raw-source types**

- official documentation pages (versioned)
- RFCs, ECMA / ISO / W3C specifications
- source code (linked by commit SHA, not branch)
- engineering blog posts from project maintainers
- conference talks (Strange Loop, GopherCon, RustConf, etc.)
- post-mortems and incident reports
- benchmark suites with reproduction instructions

**Pre-baked canonical-vocabulary suggestions**

- library — a reusable package distributed via a registry (npm, PyPI, crates.io, etc.)
- framework — a library that calls user code (inversion of control)
- runtime — the executing environment (Node.js, JVM, CPython); distinct from language
- specification — a normative document; prefer over "standard" when the document defines required behavior
- benchmark — a reproducible measurement; never an unsubstantiated performance claim
- regression — a measurable degradation between two versions
- breaking change — an API or behavior change that requires consumer updates
- deprecation — an announced future removal with a documented replacement

### Pack: legal

For legal research wikis: case law, statutes, doctrines, and the jurisdictions that bind them.

**Trigger phrases**

- law, legal, jurisprudence, court
- case, statute, regulation, doctrine
- jurisdiction, precedent, common law
- contract, tort, criminal, constitutional

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| case | a court decision | `citation`, `court`, `date`, `jurisdiction`, `parties`, `holding`, `disposition` | precedent cases as `[[<short-name>]]`, statutes as `[[Statute: <name>]]`, doctrines as `[[Doctrine: <name>]]` |
| statute | an enacted law | `citation`, `jurisdiction`, `enacted`, `effective`, `superseded-by`, `topic` | interpreting cases as `[[<short-name>]]`, related statutes as `[[Statute: <name>]]` |
| doctrine | a legal principle (e.g., qualified immunity, fair use) | `aliases`, `origin-case`, `jurisdiction`, `current-status`, `key-elements` | origin and elaborating cases as `[[<short-name>]]` |
| jurisdiction | a court system or geographic legal authority | `kind` (federal / state / international), `seat`, `governing-document`, `appellate-path` | governing document as `[[Statute: <name>]]`, courts as `[[Court: <name>]]` |
| party | a recurring litigant, agency, or attorney | `kind` (plaintiff / defendant / agency / firm), `jurisdiction`, `notable-cases` | cases as `[[<short-name>]]` |
| treatise | a secondary authority (Restatement, Wright & Miller, etc.) | `title`, `authors`, `edition`, `year`, `topic`, `weight` (mandatory / persuasive) | cited by cases as `[[<short-name>]]` |

**Suggested raw-source types**

- official reporters (U.S. Reports, F.3d, state reporters)
- statute compilations (U.S. Code, state codes)
- court PACER filings and slip opinions
- agency rulemakings and Federal Register notices
- bar association practice guides
- legal treatises and law review articles
- Westlaw / Lexis headnotes (annotated, not as primary source)

**Pre-baked canonical-vocabulary suggestions**

- holding — the binding rule announced by a court (vs. dicta)
- dicta — non-binding remarks in an opinion
- precedent — a prior decision binding on a later court within the same jurisdiction
- jurisdiction — the authority of a court to hear a matter (subject-matter or personal)
- citation — the canonical Bluebook-style identifier for a case or statute
- disposition — the procedural outcome (affirmed, reversed, remanded, vacated)
- standard of review — the deference an appellate court owes a lower court (de novo, abuse of discretion, clear error)
- circuit split — disagreement among federal circuits, signaling SCOTUS-cert potential

### Pack: medical

Includes drugs, conditions, treatments, RCTs, meta-analyses, and clinical guidelines. Built for medical evidence wikis where contested questions need their own pages.

**Trigger phrases**

- medicine, medical, clinical, health
- disease, condition, diagnosis, treatment
- drug, pharmacology, therapy
- RCT, trial, meta-analysis, guideline

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| condition | a disease, syndrome, or symptom cluster | `icd-10`, `prevalence`, `presentation`, `differential`, `first-line-treatment` | differentials as `[[Condition: <name>]]`, treatments as `[[Treatment: <name>]]` |
| treatment | a clinical intervention (procedure, regimen, lifestyle) | `kind` (pharmacological / surgical / behavioral / device), `indications`, `contraindications`, `evidence-tier`, `guideline-source` | drugs as `[[Drug: <name>]]`, supporting RCTs as `[[Trial: <name>]]`, guidelines as `[[Guideline: <name>]]` |
| drug | a pharmacological agent | `inn`, `brand-names`, `class`, `mechanism`, `indications`, `contraindications`, `interactions`, `fda-approval` | class to `[[Drug Class: <name>]]`, interactions to other `[[Drug: <name>]]` pages |
| rct | a randomized controlled trial | `nct-id`, `phase`, `n`, `intervention`, `comparator`, `primary-endpoint`, `result`, `published-in` | intervention to `[[Treatment: <name>]]`, condition to `[[Condition: <name>]]` |
| meta-analysis | a systematic review or meta-analysis | `topic`, `n-trials-included`, `inclusion-criteria`, `effect-size`, `heterogeneity`, `published-in` | each included trial as `[[Trial: <name>]]` (where notable) |
| guideline | a clinical practice guideline | `issuing-body`, `version`, `published`, `topic`, `recommendations-summary`, `evidence-grading-system` | recommendations cite `[[Trial: <name>]]` and `[[Meta-Analysis: <name>]]` |
| controversy | a contested clinical question | `question`, `positions`, `key-evidence`, `current-consensus` | each position cites supporting `[[Trial: <name>]]` or `[[Guideline: <name>]]` |

**Suggested raw-source types**

- peer-reviewed journal articles (PubMed-indexed)
- ClinicalTrials.gov registry entries
- Cochrane systematic reviews
- FDA / EMA approval documents and label inserts
- specialty society guidelines (AHA, ACS, NICE, etc.)
- UpToDate / DynaMed summaries (as tertiary, not primary)
- conference abstracts (flagged as preliminary)

**Pre-baked canonical-vocabulary suggestions**

- RCT — randomized controlled trial; the highest tier of single-study evidence
- meta-analysis — a quantitative synthesis of multiple RCTs
- effect size — a quantified outcome (NNT, hazard ratio, odds ratio); never "significant" alone
- contraindication — a condition under which a treatment must not be given
- off-label — use of a drug outside its approved indication
- evidence tier — the strength rating from a defined system (GRADE, USPSTF, etc.)
- guideline — a recommendation from a recognized body, distinct from individual studies
- equipoise — genuine uncertainty about which arm of a trial is superior

### Pack: history

For historical research wikis: events, actors, places, and the debates over what they mean.

**Trigger phrases**

- history, historical, historiography
- event, period, era, dynasty
- archive, primary source, manuscript
- war, revolution, treaty
- biography, biographical
- civilization, culture, cultural
- movement
- intellectual history, social history

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| event | a discrete historical occurrence | `date-or-range`, `location`, `participants`, `outcome`, `period` | participants as `[[<Person>]]`, locations as `[[Place: <name>]]`, period as `[[Period: <name>]]` |
| person | a historical actor | `birth-death`, `nationality`, `role`, `active-period`, `notable-events` | events as `[[Event: <name>]]`, places as `[[Place: <name>]]` |
| place | a geographic location with historical significance | `modern-name`, `historical-names`, `region`, `coordinates`, `period-of-significance` | events as `[[Event: <name>]]`, periods as `[[Period: <name>]]` |
| period | a named span of time (Late Antiquity, Meiji Era) | `start`, `end`, `region`, `defining-events`, `successor-period`, `predecessor-period` | defining events as `[[Event: <name>]]`, predecessor / successor as `[[Period: <name>]]` |
| primary-source | a contemporaneous document or artifact | `kind` (letter / chronicle / inscription / artifact), `date`, `author-or-attribution`, `archive`, `language`, `provenance-notes` | events it documents as `[[Event: <name>]]` |
| debate | a contested historiographical question | `question`, `schools`, `key-evidence`, `current-state` | each school cites `[[Primary Source: <name>]]` or named historians as `[[<Person>]]` |

**Suggested raw-source types**

- archival documents (with archive name and shelf-mark)
- inscriptions, coins, and material artifacts
- contemporaneous chronicles and letters
- peer-reviewed historical journals
- monographs from university presses
- newspaper archives (with date and edition)
- oral histories (with collection identifier)

**Pre-baked canonical-vocabulary suggestions**

- primary source — a document or artifact created during the period under study
- secondary source — a later analysis drawing on primary sources
- historiography — the study of how historians have interpreted a topic over time
- provenance — the documented chain of custody of a source or artifact
- attribution — a claim about authorship; flag as disputed when contested
- period — a named span of time bounded by defined events
- chronology — a dated sequence of events; prefer absolute dates over "around"
- school — a recognized interpretive tradition (e.g., Annales, Whig, revisionist)

### Pack: philosophy

For philosophy wikis: concepts, arguments, and the philosophers who advance them.

**Trigger phrases**

- philosophy, philosophical, ethics, metaphysics
- argument, premise, conclusion
- school, tradition, doctrine
- text, treatise, dialogue

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| concept | a philosophical idea (qualia, supervenience, virtue) | `aliases`, `domain` (epistemology / ethics / metaphysics / etc.), `first-articulated-by`, `key-distinctions` | introducing philosopher as `[[<Person>]]`, related concepts in `see-also` |
| argument | a named argument or thought experiment | `proponent`, `conclusion`, `premises`, `responses`, `domain` | proponent as `[[<Person>]]`, responses as `[[Argument: <name>]]` |
| philosopher | an individual thinker | `birth-death`, `tradition`, `key-works`, `central-claims`, `influences`, `influenced` | works as `[[Text: <title>]]`, influences and influenced as `[[<Person>]]` |
| school | a tradition (Stoicism, logical positivism, pragmatism) | `period`, `region`, `central-claims`, `key-figures`, `successor-schools` | key figures as `[[<Person>]]`, successor / predecessor as `[[School: <name>]]` |
| primary-text | a published philosophical work | `author`, `published`, `language-of-origin`, `translations-tracked`, `editions`, `summary` | author as `[[<Person>]]`, concepts introduced as `[[Concept: <name>]]` |
| debate | a long-running disagreement | `question`, `positions`, `key-arguments`, `current-state` | each position cites `[[Argument: <name>]]` and `[[<Person>]]` |

**Suggested raw-source types**

- primary texts in original language and authoritative translation
- Stanford Encyclopedia of Philosophy entries
- Internet Encyclopedia of Philosophy entries
- peer-reviewed journal articles (Mind, Nous, Philosophical Review, etc.)
- monographs from academic presses
- recorded lectures and interviews with named philosophers

**Pre-baked canonical-vocabulary suggestions**

- premise — a stated starting assumption of an argument
- conclusion — what an argument purports to establish
- valid — the conclusion follows necessarily from the premises (regardless of premise truth)
- sound — valid and with true premises
- thought experiment — an imagined scenario used to test an intuition
- tradition — a lineage of thinkers sharing methods or commitments
- distinction — a named contrast (a priori vs. a posteriori, type vs. token)
- intuition — a pre-theoretical judgment used as evidence; flag as contested when load-bearing

### Pack: security

Built around CVEs, exploits seen in the wild, advisories, and incident post-mortems. Use for any infosec knowledge base.

**Trigger phrases**

- security, infosec, cybersecurity
- vulnerability, CVE, exploit, malware
- threat actor, APT, ransomware
- patch, mitigation, advisory, post-mortem

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| vulnerability | a documented flaw | `cve-id`, `cvss`, `affected-products`, `disclosed`, `patched`, `exploit-status` | products as `[[Product: <name>]]`, threat actors as `[[Actor: <name>]]`, mitigations as `[[Mitigation: <name>]]` |
| exploit | a working attack technique | `targets-cve`, `kind` (PoC / weaponized / itw), `first-seen`, `delivery`, `payload` | target vulnerability as `[[CVE-<id>]]`, mitigation as `[[Mitigation: <name>]]` |
| mitigation | a defensive control or patch | `kind` (patch / config / detection / compensating), `applies-to`, `effectiveness`, `source` | applies-to as `[[CVE-<id>]]` or `[[Product: <name>]]` |
| threat-actor | a named adversary or group | `aliases`, `attribution-confidence`, `origin`, `motivation`, `notable-campaigns`, `ttps` | TTPs as `[[Technique: T<id>]]` (MITRE ATT&CK), campaigns as `[[Campaign: <name>]]` |
| product | a software or hardware system targeted by vulnerabilities | `vendor`, `version-tracked`, `eol-date`, `support-status`, `homepage` | vulnerabilities as `[[CVE-<id>]]` |
| advisory | a vendor or coordinator notice | `id`, `issuer`, `published`, `updated`, `affected`, `severity` | advisories cover `[[CVE-<id>]]` and `[[Product: <name>]]` |
| post-mortem | a published incident write-up | `incident-name`, `victim-or-author`, `date-of-incident`, `published`, `root-cause`, `lessons` | root cause as `[[CVE-<id>]]`, attacker as `[[Actor: <name>]]` |

**Suggested raw-source types**

- CVE / NVD entries
- vendor security advisories (Microsoft, Cisco, Apple, etc.)
- CISA known-exploited-vulnerabilities catalog
- threat-intel reports (Mandiant, CrowdStrike, Microsoft TI)
- GitHub PoC repositories (with commit SHA)
- conference talks (Black Hat, DEF CON, RSA) with slides
- incident post-mortems from victim organizations

**Pre-baked canonical-vocabulary suggestions**

- CVE — the canonical identifier for a publicly disclosed vulnerability
- CVSS — the standardized severity score; cite version (v3.1, v4.0) when used
- exploit — code or a technique that turns a vulnerability into impact
- mitigation — anything that reduces risk; distinct from a patch
- patch — vendor-supplied code fix, identified by version
- TTP — tactic, technique, or procedure; map to MITRE ATT&CK identifiers when possible
- attribution — a claim that a campaign was conducted by a named actor; always carry a confidence level
- IOC — indicator of compromise (hash, domain, IP); always timestamped because they decay

### Pack: general-research

For any research wiki that does not match a specialized pack. This is the **fallback pack** — the skill picks it when no other pack's trigger phrases match the user's stated domain. Deliberately broad: trades pre-baked specificity for applicability to any topic.

**Trigger phrases**

- research, knowledge base, notes, second brain
- (no specific keywords — used when nothing else matches)

**Page types**

| type | purpose | required frontmatter | linking conventions |
|------|---------|----------------------|---------------------|
| concept | a recurring idea or term in the domain | `aliases`, `domain`, `first-encountered-in`, `related` | first source as `[[raw/<filename>]]`, related concepts in `see-also` |
| claim | a specific assertion the wiki tracks | `statement`, `made-by`, `source`, `evidence-tier`, `status` (supported / contested / refuted) | source as `[[raw/<filename>]]`, contesting claims as `[[Claim: <id>]]` |
| source | a notable raw document worth a wiki page of its own | `kind` (paper / book / article / interview / etc.), `author`, `published`, `summary`, `key-claims` | each key claim as `[[Claim: <id>]]` |
| debate | a contested question in the domain | `question`, `positions`, `key-evidence`, `current-state` | each position cites `[[Claim: <id>]]` and `[[Source: <name>]]` |
| open-question | something the wiki has identified as unresolved | `question`, `why-it-matters`, `what-would-resolve-it`, `current-best-evidence` | best evidence as `[[Source: <name>]]` |

**Suggested raw-source types**

- books and book chapters
- peer-reviewed journal articles
- long-form articles and essays
- recorded interviews and podcasts (with transcript)
- official reports and white papers
- primary documents (when available)

**Pre-baked canonical-vocabulary suggestions**

- claim — a specific, attributable assertion (vs. a vague statement)
- source — the document or artifact backing a claim
- evidence tier — the strength rating from the source-quality protocol
- contested — disputed by named sources of comparable weight
- consensus — broad agreement among recognized experts; flag when it shifts
- open question — an explicitly unresolved issue, distinct from "we haven't checked"
- primary — first-hand or original (source, account, document)
- secondary — a later analysis drawing on primary material
