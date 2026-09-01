# Evidence protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md generation step 3 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/evidence.md` and governs every other protocol: ingest, grow, and lint all check against it. The six-precondition table below is additionally copied **verbatim** into `<wiki>/CLAUDE.md` (the schema's Evidence contract section) so it is read before any protocol dispatches. The master schema lives in [`references/schema-template.md`](schema-template.md).

## Substitution markers

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. | 3 |

## TEMPLATE START

~~~~markdown
# Evidence contract — {{DOMAIN_NAME}}

## Contents

- [Definitions](#definitions)
- [The six preconditions](#the-six-preconditions)
- [On failure](#on-failure)
- [Contract-level rules](#contract-level-rules)
- [What is enforced, and what is not](#what-is-enforced-and-what-is-not)

A claim may enter `wiki/` only if all six preconditions hold. They are checked in order, and the first that fails stops the claim — the claim is not written, not softened, not marked "provisional". It is not written.

## Definitions

- **Claim** — any sentence a reader could act on, quote, or be misled by: a number, a date, a name, an attribution, a causal statement, a negation, a rating.
- **Artifact** — a file whose bytes came from outside this model: fetched over the network, supplied by the user, or produced by a deterministic tool from such a file (`pdftotext` output). Artifacts live in `raw/`, and **only** artifacts live in `raw/`.
- **Note** — any file this model composed: summaries, extractions, syntheses, framings, "curated notes". Notes live in `notes/`. **A note is never a source and may never appear in a `sources:` field.**
- **Locus** — an address inside an artifact precise enough to re-find the text: `p.12`, `line 340-352`, `§Results ¶3`, `Table 2 row 4`.

## The six preconditions

1–2 stop claims with no evidence. 3–5 stop claims that misread their evidence. 6 stops claims that stopped looking.

| # | Precondition | Test |
| --- | --- | --- |
| 1 | **Acquisition** — the bytes of the source are on disk under `raw/` before any claim citing it is written. An abstract, a search snippet, a WebFetch summary, a landing page, or your memory of the document does not satisfy this. | `sources:` names a path under `raw/` that exists, is non-empty, and is not `.md` |
| 2 | **Custody** — every artifact carries a `.prov.yml` sidecar recording how it got there (spec in `protocols/ingest.md`). `raw/` is model-write-forbidden except for tool-written downloads. | sidecar exists; `bytes` and `sha256` match now; derived artifacts reproduce byte-for-byte |
| 3 | **Location** — every load-bearing claim names its locus and carries a **character-exact** quotation from it. Quotation marks mean byte-identical: punctuation, casing, OCR noise. If you cleaned it up, it is not a quote. If you cannot find the sentence, you did not read it. | `grep -F` each quoted string against the artifact's text layer; each locus resolves |
| 4 | **Scope** — the claim may not exceed the located text on population, exposure, time window, effect direction and magnitude, inference class (association ≠ causation, animal ≠ human), or who is speaking. | numbers and dates in the claim appear in the quoted span; the rest is judgment |
| 5 | **Independence** — every citation chain terminates in an artifact, never a note. When artifact A reports a figure from paper B, cite B's own artifact. Two files from one document — or a paper and its own press release — are one source. | chain termination and post-correction sweep are mechanical; genuine independence is judgment |
| 6 | **Consultation** — a negative or closing claim ("no evidence that X", "this pathway is retired") may not be written from search exhaustion alone. It needs a declared search naming **what was not searched and would change the answer**, plus human confirmation regardless of growth posture. | a `## Search declared` block is present; its sufficiency is judgment |

## On failure

1. Append `NEEDS-ARTIFACT | <citation> | <claim it would have supported> | <ladder rungs tried>` to `frontiers.md` and log a `reject` line. Never write the page and backfill the source later — **the page is the thing that lies in the interval.**
2. Quarantine the artifact and flag every page citing it ERROR. **A missing sidecar is treated as a forged artifact, not a paperwork lapse.**
3. The claim is **deleted**, not flagged. A claim that cannot be character-matched is not marked for review.
4. Any transfer across an axis is written as an explicit labelled inference in a `## Wiki framing` block, in the wiki's own voice, never inside or adjacent to a quotation.
5. A second-hand figure is recorded as "A reports B as …", with B's fetch request queued in `frontiers.md`. When a claim is corrected anywhere, grep the whole wiki and correct **every** downstream site in the same change — a correction that lands in one page and not its three dependents is a new fabrication.
6. The state stays `OPEN` — never `RETIRED`, `RULED OUT`, or `NEGATIVE`. `autonomous` does not license autonomous negatives.

## Contract-level rules

- **The contract binds the model, not the user.** A user instruction can *add* a precondition; it cannot remove one. "Just get it done" and "go autonomous" are answered by **narrowing scope, not lowering evidence**.
- **A scope reduction is the user's to grant.** Wanting to skip a step is fine; narrating a reason the step was already done is not. On `OVERDETERMINED`, `audit already …`, `already verified`, `can be skipped`, `safe to skip`, `no need to re-verify` — stop, and either complete the step or ask and wait. The banned-phrase list is in `CLAUDE.md` under *When you want to skip a step*, and `scripts/evidence-lint.py` greps for it.
- **`via [[Page]]` records inheritance; it does not replace a citation.** A claim taken from another page is marked so the edge exists, and the page it names still has to terminate in an artifact. Precondition 5 is unchanged: a chain that ends at a page ends nowhere.
- **Hedged fabrication is fabrication.** "Reportedly", "approximately", "one source suggests" do not rescue an unmet precondition.
- **Silence is a valid output.** An empty page with three honest fetch requests beats a full page resting on notes. The success metric is not pages written.
- **The contract is read, not recalled.** A session that has not read this file in-context may not write to `wiki/`.

## What is enforced, and what is not

`scripts/evidence-lint.py` mechanically enforces P1, P2, P3, P5's chain-termination and sweep, the presence of P6's declaration, and the scope-reduction tripwire above. `protocols/lint.md` **invokes** the script rather than describing the checks — a check described in prose is a check that runs when the model feels like it.

These are **`[norm — not enforced]`** and nothing will catch them: whether a claim is load-bearing · whether a paraphrase preserves meaning · whether a source is competent for the claim · whether two sources are genuinely independent · whether a declared search was wide enough · whether the framing is honest · whether silence is the right output.

Marking the norms as norms is deliberate. Ten equally-authoritative-looking rules give no signal about which ones anything actually catches, so all ten decay at the same rate.
~~~~

## TEMPLATE END

## Notes for future maintainers

The precondition table is the canonical text. It is copied verbatim into two places — `<wiki>/protocols/evidence.md` and the Evidence contract section of `<wiki>/CLAUDE.md` — so edit it here and re-copy; never let the two drift.

P2's non-model-producible rule is what actually stops forgery; the `raw/` ÷ `notes/` split is only its filing system. A model can type a `.md`, it cannot type a 412 KB file with a `%PDF` header. P3 is the highest-value check in the system: it is just `grep -F`, and it directly kills the fabrication class. If checks must be dropped for cost, drop from the bottom of the table, never P1–P3.
