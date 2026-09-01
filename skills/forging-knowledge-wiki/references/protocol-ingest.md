# Ingest protocol template

## Contents

- [When to load this file](#when-to-load-this-file)
- [Substitution markers](#substitution-markers)
- [TEMPLATE START](#template-start)
- [TEMPLATE END](#template-end)

## When to load this file

Load this file at SKILL.md interview step 11 alongside the other protocol templates. The instantiated output lands at `<wiki>/protocols/ingest.md` and becomes the workflow the wiki executes whenever a new file appears in `raw/` or the user pastes a URL/source for ingestion. The master schema for the host wiki lives in [`references/schema-template.md`](schema-template.md); this file slots underneath it as one of the operational protocols referenced by the Operating protocols table in `<wiki>/CLAUDE.md`.

## Substitution markers

The skill must replace every `{{...}}` marker below with the corresponding interview answer before writing the output. Only the four markers in this table appear in the template; renaming any of them silently will break the cross-check diff in Task 7's validation step.

| Marker | Maps to | Interview step |
| --- | --- | --- |
| `{{DOMAIN_NAME}}` | Domain name — same value substituted into the schema template's H1. Used here in the protocol's title line. | 3 |
| `{{SOURCE_POSTURE_NOTE}}` | Paragraph emphasis-shaper based on the dominant source type. Example for a paper-heavy wiki: "Most ingests for this wiki are research papers; ingest-step 4 (discuss key takeaways) typically requires user confirmation given paper density." Web-heavy, interview-heavy, and mixed wikis get analogous shapers. | 6 |
| `{{GROWTH_POSTURE}}` | One of `pause-per-ingest`, `batch-of-N`, or `autonomous`. Drives the Pause-or-batch behavior section. | 10 |
| `{{RETRIEVAL_CHANNELS}}` | The channels this user actually has, with any rate-limit or ToS constraint named alongside each. Rungs 7 and 8 of the ladder reference them by name; substituting a guess here is worse than substituting nothing. If the user named none, write `open web only`. | 5f |

## TEMPLATE START

~~~~markdown
# Ingest protocol — {{DOMAIN_NAME}}

## Contents

- [When this protocol applies](#when-this-protocol-applies)
- [Acquisition — before step 1](#acquisition--before-step-1)
- [The 8-step ingest workflow](#the-8-step-ingest-workflow)
- [Provenance sidecars](#provenance-sidecars)
- [Image runs](#image-runs)
- [Per-source-type notes](#per-source-type-notes)
- [Pause-or-batch behavior](#pause-or-batch-behavior)
- [Failure handling](#failure-handling)

## When this protocol applies

A new file lands in `raw/`, OR the user pastes a URL/source for ingestion, OR a source is named that is not yet on disk — that last case starts at Acquisition below, not at step 1.

## Acquisition — before step 1

Getting the bytes is part of this protocol, not a precondition of it. Work the ladder **in order** and record which rungs you tried; a permission denial or a single failed fetch is not the bottom of the ladder.

**Channels available to this wiki:** {{RETRIEVAL_CHANNELS}} — rungs naming a channel that is not on that list are skipped, not attempted, and any rate-limit or ToS constraint stated there binds every rung below.

1. Direct fetch of the URL as given.
2. Publisher or DOI landing page, then follow it to the actual file link.
3. Open-access mirror — repository, preprint server, institutional archive.
4. Exact title in quotes, searched for an alternate host.
5. The author's own page, lab site, or posted copy.
6. Web archive snapshot of the exact URL.
7. Browser automation, for anything needing JavaScript or a session.
8. A subscription or institutional login the user has named as available.
9. Browser through the publisher with the user in the loop — ask them to open it and save the file.

**Blocked source.** If a required source cannot be obtained after exhausting the ladder: do not substitute, do not lower the tier, do not write the page. Record `BLOCKED: <source> — <rungs tried>` in `frontiers.md`, log a `reject` line, and surface it to the user.

**Never write a page whose central claim rests on a source you could not obtain.** A missing page is recoverable; a page built on substitutes is not. Adjacent papers are not the paper. `NEEDS-FETCH` is not a citation.

## The 8-step ingest workflow

1. **Run source-acceptance check.** Load `protocols/source-quality.md`. Run the two-pass acceptance checklist against the source. If REJECT, stop, log the rejection in `log/YYYY-MM.md` with reason, and DO NOT save to `raw/`. If ACCEPT-WITH-FLAG, save to `raw/` with the flag captured in frontmatter. The `raw/` filename convention is `YYYY-MM-DD_<slug>.<ext>` so chronological listing matches ingest order, under a **filename cap of 80 characters** for the whole basename. The slug is an identifier, not a description: the source's own long title, its subtitle, and the topics it covers go in the sidecar's `title:` and `topics:` fields, which are searchable and cost nothing to change. A filename costs something to change — in the field they reached **269 characters**, and once a page cites one, renaming it is a sweep of every `[[raw/…]]` link that names it. `scripts/evidence-lint.py` warns at the cap, which is early enough that the rename is still free.
   **`raw/` takes artifacts only** — the fetched bytes as fetched, plus deterministic tool extracts of them. Anything you compose *about* the source is a note: it goes to `notes/<slug>.md` and may never appear in a `sources:` field. **If you wrote it, it is not raw.**
2. **Read source completely.** Don't skim. Note the actual claims, the supporting evidence, and the citation chains. If the source cites a paper that contradicts an existing wiki page, flag the citation now — step 7 will need it.
3. **Identify affected wiki pages.** Grep `index.md` for related concepts and named entities. Compile a list of pages this source touches or contradicts. A "touch" means the source provides new evidence for, against, or alongside an existing claim. Pages with no overlap go on a separate "new-page candidates" list.
4. **Discuss key takeaways with user.** Surface 3-5 main findings, name affected pages, ask "shall I proceed with these page edits?" — UNLESS growth-posture is `autonomous`, in which case proceed without confirmation. The takeaway format is one bullet per finding, each ending with `→ affects: [[page-a]], [[page-b]]` or `→ new page: <proposed-title>`.
5. **Write or update the summary page in `wiki/<category>/`.** New source → new summary page. Existing source addressed elsewhere → update existing page. Use the page-type-appropriate frontmatter from `protocols/page-types.md`. Every page gets at minimum: `title`, `type`, `sources: [[raw/<filename>]]`, `created`, `updated`. `sources:` may name only files under `raw/` — a `notes/` entry is a lint Error, not a warning. Updates bump `updated` and append to `sources` rather than overwriting.
6. **Update `index.md`.** Add the new page entry under the right category with a one-line summary. If the page is an update rather than a new entry, refresh the one-line summary in place — outdated summaries are a common silent-rot vector.
7. **Update affected concept pages and add backlinks.** Every linker-to is responsible for the backlink — when wiki/A.md adds `[[B]]`, also edit wiki/B.md to include `[[A]]` in see-also. Contradictions get an explicit `## Disputed by` section on the page being contradicted, citing the new source; do not silently overwrite the older claim.
   **If the new source falsifies rather than disputes** — the older claim is not merely challenged, it is wrong — run the Retraction section of `CLAUDE.md` instead: strike in place, ledger line, and the downstream sweep. The sweep is not optional and not scoped to citers: grep the corrected phrase across the whole of `wiki/`, and record the count in the ledger even when it is zero. Cleaning a source does not propagate to the pages that copied it — in the field one fabricated source reached four levels deep, because level-3 pages inherited the phrasing without ever re-citing it.
8. **Append to the current log period** — `log/YYYY-MM.md` for this month, never `log.md`, which only lists the periods. Single line: `## [YYYY-MM-DD HH:MM] ingest | <title> | <one-line summary>`. The one-line summary is the same text you wrote into `index.md` at step 6 — copy it, do not re-summarize.

## Provenance sidecars

Every artifact in `raw/` carries a sidecar at `raw/<file>.prov.yml` recording how the bytes got there. No sidecar, no citation: **a missing sidecar is treated as a forged artifact, not a paperwork lapse** — the artifact is quarantined and every page citing it flags ERROR.

```yaml
artifact: "raw/X.pdf"
title: "The source's own title, in full, however long"
topics: [pre-infusion, channeling]  # what the filename must not try to carry
obtained: fetch                 # fetch | user-supplied | capture | derived
obtained-at: 2026-08-19T14:02:11Z
obtained-from: "https://…"      # the exact URL fetched — never a landing page you did not fetch
obtained-by: WebFetch           # the tool that wrote the bytes; "human" for user-supplied
bytes: 412337
sha256: 3f9c…
derived-from: "raw/X.pdf"       # derived artifacts only
derived-by: "pdftotext -layout raw/X.pdf raw/X.pdf.txt"
```

`title:` and `topics:` are the sidecar's half of the filename cap: an artifact has no frontmatter of its own, so its sidecar is where the descriptive text lives. Grep them to find a source; do not read the filename for meaning.

**Non-model-producible, or custody is only attested.** A model can type a `.md`; it cannot type a 412 KB file with a `%PDF` header. An artifact must be binary/markup, or the byte-exact output of a deterministic tool run over such a file. Anything else records `custody: attested`, and an attested artifact may not be the sole support for a load-bearing claim.

**Honest limit, stated here rather than assumed:** a hash proves the file has not changed since it was recorded. It does not prove the bytes came from the URL claimed. The artifact's kind, not its hash, is what makes acquisition verifiable — which is why the rule above is the anti-forgery mechanism and the `raw/` ÷ `notes/` split is only its filing system.

## Image runs

Some evidence arrives as a run of frames rather than a document — a walkthrough, a scroll through something that cannot be downloaded, a session that has to be shown. The convention, which converged independently in two field sessions before anything specified it:

**`raw/<topic>/NN_<desc>.png`** — one directory per topic, a zero-padded number in capture order, a short slug. The topic directory does not count against the filename cap; the cap is on the basename, and `NN_<desc>.png` sits far under it.

- **The number is capture order and is never reassigned.** Frames are cited by path, so renumbering rewrites every citation — the filename-cap argument at a smaller scale. A withdrawn frame leaves its number empty, and `scripts/evidence-lint.py` notes the gap rather than guessing whether a capture failed or a frame was dropped. Say which in the log line.
- **Every frame carries its own `.prov.yml`.** A run does not share one sidecar; custody is per artifact. Record `obtained: capture`, with `obtained-from:` naming the URL or application that was on screen and `obtained-by:` the tool that took it.
- **A screenshot has no text layer.** A claim quoting text visible in a frame needs a deterministic extract beside it (`NN_<desc>.png.txt`, with `derived-by:` recording the OCR command); without one the quote cannot be checked, and lint says so instead of passing it. The locus for an image claim is the frame plus where in the frame — `03_settings.png, right panel` — never a line number.

## Per-source-type notes

{{SOURCE_POSTURE_NOTE}}

The posture note above tunes step 4's confirmation threshold and step 2's reading depth. It does not override the 8-step structure; it shifts emphasis within it.

## Pause-or-batch behavior

Configured posture for this wiki: **{{GROWTH_POSTURE}}**.

The three modes the skill supports:

- **pause-per-ingest:** confirm with user at step 4 of every ingest. Highest interruption cost, highest user control. Use when ingests are rare and consequential, or when the user is still calibrating the wiki's voice.
- **batch-of-N (default N=5):** proceed autonomously through 5 ingests, then surface a batch summary for review before continuing. The batch summary names every page touched, every backlink added, and any sources flagged at step 1. Use as the default for healthy mid-life wikis.
- **autonomous:** proceed without confirmation; lint catches issues retroactively. Step 4 still produces an internal takeaway list (logged to `log/YYYY-MM.md`) so the trail is auditable, but no user prompt is issued. Use when the user explicitly opts in and lint cadence is high.

If the configured value here is `batch-of-N` with a concrete N (e.g. `batch-of-3`), use that N. Otherwise default to 5.

## Failure handling

- **REJECT logging.** Append a line to `log/YYYY-MM.md` with format `## [YYYY-MM-DD HH:MM] reject | <source> | <reason>`. Do not write to `raw/`. The rejected source can be re-submitted later if the reason was situational (e.g. paywall, broken PDF) rather than substantive.
- **Retraction logging.** A retraction gets its own line, parallel to `ingest`: `## [YYYY-MM-DD HH:MM] retract | <claim> | <source that falsified it>`. It is a separate operation from the ingest that produced it, because a reader asking "what did this wiki stop believing, and when" should not have to read every ingest line to find out.
- **Partial ingest recovery.** If step 5, 6, or 7 fails mid-way (write error, user interrupt, model context exhaustion), log the partial state in `log/YYYY-MM.md` with format `## [YYYY-MM-DD HH:MM] ingest-partial | <title> | failed at step <N> | <state>`. On the next ingest, re-check whether prior partial work needs cleanup before starting the new one. Never leave `index.md` and `wiki/` out of sync silently — a page in `wiki/` without an `index.md` entry, or vice versa, must be reconciled before the next ingest proceeds.
- **Source-quality protocol mismatch.** If `protocols/source-quality.md` itself is missing or unreadable, refuse the ingest and surface the error to the user. Do not fall back to an inline approximation of the acceptance checklist; the protocol file is the canonical source. The fix is to restore or regenerate `protocols/source-quality.md`, then retry.

## Worked example: step 4 takeaway list

Given a freshly-read source on (say) pre-infusion timing, a well-formed step 4 prompt looks like:

```
3 takeaways from <source-title>:

- 5-second pre-infusion at 3 bar reduces channeling on dark roasts → affects: [[pre-infusion]], [[channeling]]
- Effect inverts on light roasts: longer pre-infusion increases sourness → new page: pre-infusion-by-roast
- The cited 2019 study uses a single-group basket; results may not transfer → affects: [[basket-types]]

Shall I proceed with these page edits?
```

If the user says yes, proceed to step 5. If the user pushes back on a specific takeaway, drop or revise it before continuing — do not commit to a page edit the user has rejected.
~~~~

## TEMPLATE END

## Notes for future maintainers

The 8-step count is load-bearing. Task 9 (lint protocol) inspects log lines and assumes ingest produces exactly the artifacts steps 5-8 describe (a wiki page, an `index.md` entry, backlinks on touched pages, a log line). Adding or removing a step here means updating the lint protocol's expectations. Reordering steps 1-3 is also dangerous: the source-acceptance gate must precede the read so that rejected sources do not consume model context.
