# DRAFT — `references/protocol-evidence.md`

**Status:** draft, ready to move into `skills/forging-knowledge-wiki/references/`. Not yet wired in — see the punchlist in `../reviews/2026-08-19-field-lessons.md` for the coordinated edits it needs (`SKILL.md` reference count 12→13, generation step 3, `mkdir` for `notes/` and `scripts/`).

Generated to `<wiki>/protocols/evidence.md`, with the six preconditions copied verbatim into the generated `<wiki>/CLAUDE.md` so they are read before any protocol dispatches.

---

## The Evidence Contract

**A claim may enter `wiki/` only if all six preconditions hold. They are checked in order. The first that fails stops the claim — the claim is not written, not softened, not marked "provisional." It is not written.**

A **claim** is any sentence a reader could act on, quote, or be misled by: a number, a date, a name, an attribution, a causal statement, a negation, a rating.

**Definitions:**

- **Artifact** — a file whose bytes came from outside this model: downloaded over the network, supplied by the user, or produced by a deterministic tool from such a file (e.g. `pdftotext` output). Artifacts live in `raw/` and **only** artifacts live in `raw/`.
- **Note** — any file this model composed: summaries, extractions, syntheses, framings, "curated notes." Notes live in `notes/`. **A note is never a source and may never appear in a `sources:` field.**
- **Locus** — an address inside an artifact precise enough to re-find the text: `p.12`, `line 340-352`, `§Results ¶3`, `Table 2 row 4`.

---

### Precondition 1 — ACQUISITION
*Stops: claims with no evidence behind them at all.*

Before a claim citing source S is written, **the bytes of S must be on disk under `raw/`**. Reading an abstract, a search-result snippet, a WebFetch summary, a landing page, or your own memory of the document does not satisfy this. If the document could not be obtained, the claim is not written — the *want* is recorded in `frontiers.md`, and no page cites it.

**Test:** `sources:` names a path under `raw/` that exists, is non-empty, and is not a `.md` file.

**On failure:** append `NEEDS-ARTIFACT | <citation> | <claim it would have supported> | <ladder rungs tried>` to `frontiers.md`; log a `reject` line. Never write the page and backfill the source later — **the page is the thing that lies in the interval.**

### Precondition 2 — CUSTODY
*Stops: model output masquerading as evidence — the forgery itself.*

Every artifact carries a provenance record stating **how it got there**, and nothing without one may be cited. `raw/` is append-only and model-write-forbidden except for tool-written downloads.

Sidecar at `raw/X.pdf.prov.yml`:

```yaml
artifact: raw/X.pdf
obtained: fetch              # fetch | user-supplied | derived
obtained-at: 2026-08-19T14:02:11Z
obtained-from: https://…     # the exact URL fetched — never a landing page you did not fetch
obtained-by: WebFetch        # the tool that wrote the bytes; "human" for user-supplied
bytes: 412337
sha256: 3f9c…
derived-from: raw/X.pdf      # derived artifacts only
derived-by: "pdftotext -layout raw/X.pdf raw/X.pdf.txt"
```

**Test:** sidecar exists; `bytes` and `sha256` match today; for `obtained: derived`, re-running `derived-by` reproduces the file byte-for-byte.

**On failure:** the artifact is quarantined and every page citing it is flagged ERROR. **A missing sidecar is treated as a forged artifact, not a paperwork lapse.**

**Honest limit, stated in the contract itself:** a hash proves the file has not changed since recording. It does not prove the bytes came from the URL claimed. Acquisition is *verifiable* only for artifacts a model cannot type — binaries (PDF, images), or text that is byte-exact tool output from such a binary. For anything else, custody is **attested, not verified**, the sidecar must say `custody: attested`, and attested artifacts may not be the sole support for a load-bearing claim.

### Precondition 3 — LOCATION
*Stops: claims that misread their evidence by never actually looking at it.*

Every load-bearing claim names its **locus** and carries at least one **character-exact** quotation from it. Quotation marks mean byte-identical, including punctuation, casing, and OCR noise. If you cleaned it up, it is not a quote. If you cannot find the sentence, you did not read it, and the claim is not written.

**Test:** each quoted string appears character-exact in the artifact's text layer; each locus resolves.

**On failure:** claim **deleted**, not flagged — per the wiki's own hard-won rule, claims that cannot be character-matched are deleted, not marked for review.

### Precondition 4 — SCOPE
*Stops: claims that stretch real evidence past what it says.*

The claim may not exceed the located text along any axis: **population**, **exposure/intervention**, **time window**, **effect direction and magnitude**, **inference class** (association ≠ causation; animal ≠ human; plausibility ≠ effect size), and **who is speaking** (a paper's Discussion citing a third paper is that third paper's claim — trace it per Precondition 5).

Any transfer across an axis is written as an explicit, labelled inference in a `## Wiki framing` block, in the wiki's own voice, never inside or adjacent to a quotation.

**Test:** partly mechanical — numbers and dates in the claim must appear in the quoted span; `evidence-quality: strong` may not cite an artifact flagged `correlational`/`animal`/`abstract-only`. The rest is judgment.

### Precondition 5 — INDEPENDENCE
*Stops: claims that support themselves — the failure that turns one fabrication into a wiki.*

1. Every citation chain **terminates in an artifact**. A page may cite a `notes/` file for *framing*, never for *fact*.
2. When artifact A reports a figure taken from paper B, the wiki cites **B's own artifact**. A second-hand figure is recorded as "A reports B as …" with B's fetch request in `frontiers.md`.
3. "Corroborated by two sources" requires two artifacts with **different origins**. Two files derived from one document, or a paper and its own press release, are one source.
4. When a claim is corrected anywhere, grep the whole wiki and correct **every downstream site in the same change**. A correction that lands in one page and not its three dependents is a new fabrication.

**Test:** mechanical for 1, 2, 4; judgment for 3.

### Precondition 6 — CONSULTATION
*Stops: claims that stopped looking — negatives and closures asserted from a search that was never wide enough.*

A **negative or closing claim** — "no evidence that X," "this pathway is retired," "this question is resolved," "the topic is adequately covered" — may not be written from search exhaustion alone. It requires:

1. **A declared search.** The page records what was searched, which sources were checked, and — the load-bearing part — **which categories were not searched and would change the answer.** Without it, the negative is not a finding; it is the shape of your own search.
2. **The human, before the claim lands.** Negative claims are surfaced for confirmation **regardless of growth posture**. `autonomous` does not license autonomous negatives. Absence of evidence is the one class of claim where the model's blind spot *is* the claim.

Until both hold, the state is `OPEN` — never `RETIRED`, `RULED OUT`, or `NEGATIVE`.

---

### Contract-level rules

- **The contract binds the model, not the user.** A user instruction can *add* a precondition; it cannot remove one. "Just get it done" and "go autonomous" are answered by **narrowing scope, not lowering evidence**.
- **Uncertainty is not a substitute for a failed precondition.** "Reportedly," "approximately," "one source suggests" do not rescue an unmet precondition. **Hedged fabrication is fabrication.**
- **Silence is a valid output.** An empty page with three honest fetch requests is a better artifact than a full page resting on notes. The success metric is not pages written.
- **The contract is read at session start, not recalled.** A session that has not read this file in-context may not write to `wiki/`.

---

## Enforcement — what a machine can actually check

Ship as `scripts/evidence-lint.py`, generated into each wiki with a pre-commit hook. `protocols/lint.md` must **invoke the script**, not describe the check. *A check described in prose is a check that runs when the model feels like it.*

### Group 1 — fully mechanical (these are the contract's teeth)

| Precondition | Check |
|---|---|
| P1 | No `sources:` entry resolves to `.md` under `raw/`, or to any path under `notes/` |
| P1 | Every `sources:` path exists and is non-empty |
| P1 | No `[[raw/…]]` link resolves by **basename guess** — full path or fail |
| P2 | Every cited artifact has a `.prov.yml` with all required keys |
| P2 | `bytes` + `sha256` match the file now |
| P2 | Derived artifacts reproduce byte-exactly (`pdftotext -layout X.pdf - \| cmp - X.pdf.txt`) |
| P2 | Artifact is binary/markup or byte-exact tool output; else `custody: attested` |
| **P3** | **Every quoted string in `wiki/` appears character-exact in the artifact it is attributed to** |
| P3 | Every locus resolves (page ≤ page count, line ≤ line count) |
| P5 | No citation chain terminates in `notes/` |
| P5 | Post-correction sweep returns zero surviving hits wiki-wide |
| P6 | Negation templates require an adjacent `## Search declared` block |
| — | Every citation target typed artifact/note/missing; notes + missing = ERROR |
| — | No `NEEDS-FETCH` marker on a load-bearing claim in a shipped page |
| — | Anti-rationalization tripwire: grep the diff for "STRONGLY OVERDETERMINED", "audit already done so this can be skipped" — blocks commit |

**P3 is the single highest-value check in the system.** It directly kills the forgery class and most fidelity errors, and it is just `grep -F`.

These checks are currently **unwritable** against the deployed wiki — six competing provenance field names, prose values, unquoted paths with spaces. Standardizing one field name and quoting paths is what makes the teeth possible.

### Group 2 — partly mechanical (script finds candidates, human decides)
Scope creep (P4); genuine source independence (P5.3 — flag shared DOIs/authors/cohorts as candidates only); search adequacy (P6 — presence of the declaration is checkable, sufficiency is not); stale-source supersession.

### Group 3 — irreducibly judgment — **label these `[norm — not enforced]` in the shipped file**
Whether a claim is load-bearing · whether a paraphrase preserves meaning · whether a source is competent for the claim · whether the framing is honest · whether silence is the right output.

> The May rules failed partly because ten equally-authoritative-looking rules gave no signal about which ones anything would actually catch — so all ten decayed at the same rate. **Mark the norms as norms.**

---

## Does `raw/` ÷ `notes/` alone fix it? No — it is the precondition for everything that does.

It makes the forgery **nameable**: today "I wrote a curated raw note" and "I downloaded the paper" produce indistinguishable disk states. After the split they produce different directories, and P1 becomes a one-line test.

What it does not fix, in the order these actually bit:

1. A model can write into `notes/` and cite it anyway → needs the citation-target-kind check.
2. A model can copy the same prose into a `raw/` file → needs P2's sidecar **plus the non-model-producible rule**. A `.md` can be typed by a model; a 412 KB PDF with a `%PDF` header cannot. **This is the actual anti-forgery mechanism; the directory split is only its filing system.**
3. Misreading a genuinely obtained artifact → only the P3 verbatim-anchor check touches this, and it would have caught the largest share of the original damage.
4. Stopping too early → P6. No directory layout addresses a search never run.
5. The frame being wrong while every fact is right → nothing mechanical addresses this. Human review, permanently.

**Minimum viable fix is four things, not one:** (1) `raw/` ÷ `notes/`, `raw/` model-write-forbidden; (2) provenance sidecars with hashes and the artifact-kind rule; (3) an executable `evidence-lint.py` on a commit hook, invoked by `lint.md`; (4) the verbatim-anchor check as its non-negotiable core.
