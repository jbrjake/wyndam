---
id: wy-pwd849c
title: Test evidence-lint.py against a committed fixture wiki
status: done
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
- 2026-08-20T11:22Z open→doing — claimed by claude (2776bb40)
- 2026-08-20T11:54Z doing→done — verify exit 0 @ f9476b3+1

## comments
- 2026-08-20T11:54Z [claude (2776bb40)] Shipped in f9476b3. tests/fixtures/wiki/ plus tests/test-evidence-lint.sh
  and tests/fixture-tool.py. 36 assertions, all green; validate-plugin-
  structure.sh still 0/0.
  
  Coverage against the list in this task: every item is asserted. The two
  additions beyond the list are wiki/declared.md (P6's positive case — a
  negative claim WITH its declared-search block must stay silent, which the
  brief did not ask for but is the half that catches an over-eager NEGATION_RE)
  and gate pass-through on malformed stdin (a gate that crashes on junk blocks
  every write in the host wiki the day something upstream changes shape).
  
  Not done, deliberately: NEGATION_RE was left as-is. The handoff on wy-ybc3qmp
  suggested extending the phrase list, but the six phrases already there cover
  the classes the contract names, and widening the regex without a corpus to
  tune against trades false negatives for false positives blind. If it should
  grow, that wants its own task with real wiki prose to test against.
  
  Caveat on this task's own verify: `all(exists …, contains … /UNGROUNDED/)`
  proves the test file exists and mentions the string. It does not run the
  suite — meshwork's approval-free `run` form is cargo-only, and a shell verify
  gates per-clone. So the suite passing is attested by this session having run
  it (and mutation-tested it), not by close. Anyone touching the assets should
  run `bash tests/test-evidence-lint.sh` by hand.
  
  Mutation results, asset restored after each: P6 check disabled → 2 failures;
  PAGE_ERROR_LINES 600→900 → 3 failures; gate forced to return 0 → 3 failures.
