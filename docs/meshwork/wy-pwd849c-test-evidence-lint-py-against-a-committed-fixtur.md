---
id: wy-pwd849c
title: Test evidence-lint.py against a committed fixture wiki
status: open
labels: [p1]
discovered-from: wy-1xjybyg
verify: "all(exists tests/test-evidence-lint.sh, contains tests/test-evidence-lint.sh /UNGROUNDED/)"
docs:
  - skills/forging-knowledge-wiki/references/protocol-lint.md#§-run-the-script-first
seq: 45
created: 2026-08-19T20:13Z
---
`assets/evidence-lint.py` and `assets/evidence-gate.py` shipped in fe48484 with no test in the repo. They were exercised against a throwaway fixture in a scratchpad directory, which is gone — so today nothing in `tests/` proves either one still works, and a regression would land silently in every wiki generated afterward.

That is this project's own finding one level up: *a check that produces no evidence of having run is indistinguishable from a check that never ran.* The enforcement script is now the load-bearing artifact in the skill, and it is the least tested thing in the repo.

Ship `tests/fixtures/wiki/` — a small wiki tree carrying one clean page and one page that trips every error class — plus `tests/test-evidence-lint.sh` asserting the expected finding set. Cover, at minimum:

- ungrounded raw (`UNGROUNDED`), prose-in-raw warning
- `sources:` naming `notes/`, a missing path, an empty file, a `.md` under `raw/`
- quote-grep miss, and a correct quote producing silence
- sidecar missing, `bytes` mismatch, `sha256` mismatch
- `[[raw/x]]` basename-guess resolution failure
- locus past end of the text layer, `NEEDS-FETCH` survival, negation without `## Search declared`
- size ceilings at 400/600 lines and 50/100 KB

Also drive `evidence-gate.py` with a `PreToolUse` payload on stdin and assert exit 2 on a fabricated quote, exit 0 on a true one — the block path is what actually protects a wiki, and it is the easiest to break by accident.

Note the fixture needs real `bytes`/`sha256` values in its sidecars, so generate them in the test rather than hard-coding, or the test rots the first time a fixture byte changes.

## log
- 2026-08-19T20:13Z created
