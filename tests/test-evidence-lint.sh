#!/usr/bin/env bash
# Tests for skills/forging-knowledge-wiki/assets/evidence-lint.py and
# evidence-gate.py, driven against tests/fixtures/wiki.
#
# Run from repo root:  bash tests/test-evidence-lint.sh
#
# Requires: python3 (standard library only — no venv, no PyYAML).
#
# Why this exists: the two scripts are the load-bearing artifacts in the skill.
# Everything else in references/ is prose a model may or may not follow; these
# two are the part that actually blocks a write. They shipped in fe48484 with
# no test, which is this project's own finding turned on itself — a check that
# produces no evidence of having run is indistinguishable from one that never
# ran.
#
# Shape of the suite:
#   1. the dirty fixture trips every error class, once each, by name
#   2. the clean fixture trips nothing and exits 0  (the half that catches a
#      linter which has regressed into failing everything)
#   3. the gate blocks a fabricated quote and passes a true one, on both the
#      Write and the Edit path

set -uo pipefail

repo_root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$repo_root"

command -v python3 >/dev/null || { echo "ERROR: python3 required" >&2; exit 2; }

LINT="skills/forging-knowledge-wiki/assets/evidence-lint.py"
GATE="skills/forging-knowledge-wiki/assets/evidence-gate.py"
TOOL="tests/fixture-tool.py"
FIXTURE="tests/fixtures/wiki"

for f in "$LINT" "$GATE" "$TOOL" "$FIXTURE"; do
  [[ -e "$f" ]] || { echo "ERROR: missing $f" >&2; exit 2; }
done

pass=0
fail=0
ok()   { echo "ok    $*"; pass=$((pass + 1)); }
bad()  { echo "FAIL  $*" >&2; fail=$((fail + 1)); }

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

DIRTY="$TMP/dirty-root"
CLEAN="$TMP/clean-root"

python3 "$TOOL" seal "$FIXTURE" "$DIRTY" || { echo "ERROR: seal failed" >&2; exit 2; }

# The clean root is the fixture minus every file authored to fail. If a new
# failing fixture is added, add it here too or this half stops proving silence.
python3 "$TOOL" seal "$FIXTURE" "$CLEAN" || { echo "ERROR: seal failed" >&2; exit 2; }
rm -f "$CLEAN/wiki/dirty.md" "$CLEAN/wiki/oversize.md" "$CLEAN/wiki/warnsize.md" \
      "$CLEAN/wiki/bad-retraction.md" "$CLEAN/wiki/silent-strike.md" \
      "$CLEAN/index.md" "$CLEAN/log.md" "$CLEAN/STATE.md" \
      "$CLEAN/raw/ungrounded.md" "$CLEAN/raw/prose-beside.md" \
      "$CLEAN/raw/no-sidecar.txt" "$CLEAN/raw/empty.txt" \
      "$CLEAN/raw/bytes-mismatch.txt" "$CLEAN/raw/bytes-mismatch.txt.prov.yml" \
      "$CLEAN/raw/hash-mismatch.txt" "$CLEAN/raw/hash-mismatch.txt.prov.yml" \
      "$CLEAN/notes/verify/no-target.verify.md" \
      "$CLEAN/notes/verify/absent-page.verify.md" \
      "$CLEAN/notes/verify/no-commit.verify.md" \
      "$CLEAN/log/2026-06.md" "$CLEAN/log/2026-07.md" \
      "$CLEAN"/raw/2026-06-11_a*.txt   # the over-cap filename seal generates

# ---------------------------------------------------------------- dirty root

out="$(python3 "$LINT" --root "$DIRTY" 2>&1)"
code=$?

[[ $code -eq 1 ]] && ok "dirty fixture exits 1" \
                  || bad "dirty fixture exit: want 1, got $code"

# One assertion per error class the contract names. The grep is on the message
# text so a reworded message fails loudly rather than passing on a stale match.
expect() {
  local label="$1" pattern="$2"
  if grep -qF -- "$pattern" <<<"$out"; then ok "$label"; else
    bad "$label — no line matching: $pattern"
  fi
}

# For the few assertions that must tolerate a generated line number.
expect_re() {
  local label="$1" pattern="$2"
  if grep -qE -- "$pattern" <<<"$out"; then ok "$label"; else
    bad "$label — no line matching /$pattern/"
  fi
}

expect "P1 ungrounded raw"          "UNGROUNDED: no non-.md sibling artifact"
expect "P1 sources: names a note"   "names \`notes/note.md\` — a note is never a source"
expect "P1 sources: path missing"   "names \`raw/missing.txt\`, which is not on disk"
expect "P1 sources: file empty"     "names \`raw/empty.txt\`, which is empty"
expect "P1 sources: .md under raw/" "names \`raw/prose-beside.md\` — a .md under raw/ is not an artifact"
expect "P1 basename-guess link"     "\`[[raw/nested/clean-source.txt]]\` does not resolve"
expect "P1 basename-guess hint"     "full path or fail"
expect "P1 notes link unresolved"   "\`[[notes/absent-note.md]]\` does not resolve"
expect "P2 sidecar missing"         "has no no-sidecar.txt.prov.yml"
expect "P2 sidecar bytes mismatch"  "sidecar declares 999999"
expect "P2 sidecar sha256 mismatch" "sha256 mismatch"
expect "P3 quote not in artifact"   "quote attributed to \`raw/clean-source.txt\` is not in it"
expect "P3 locus past end"          "locus line 9999 exceeds"
expect "P6 negation undeclared"     "negative or closing claim with no \`## Search"
expect "marker survives"            "NEEDS-FETCH marker in a shipped page"
expect "tripwire in a page"         "\`wiki/dirty.md\` — \"overdetermined\""
expect_re "tripwire in log.md"      '^- `log\.md:[0-9]+` — "audit already"'
# The rotation moves the entries; if the tripwire did not move with them, the
# fix would have opened the blind spot it was meant to close.
expect_re "tripwire in a log period" '^- `log/2026-06\.md:[0-9]+` — "safe to skip"'
expect "log.md holds periods, not entries" "in the period index — entries append to \`log/YYYY-MM.md\`"
expect "tripwire names both exits"  "ask the user for the reduction and wait"
# dirty.md wraps "can be / skipped" across a line break. Prose wraps constantly,
# so a tripwire a newline walks through is not a tripwire — this asserts the
# match runs on whitespace-normalized text and not on raw lines.
expect "tripwire crosses a wrap"    "\`wiki/dirty.md\` — \"can be skipped\""
expect "strike with no ledger"      "struck-through text with no \`## Retracted\` ledger"
expect "ledger names no artifact"   "\`## Retracted\` entry names no disconfirming artifact"
expect "ledger records no sweep"    "entry records no downstream sweep"
expect "verify record has no target" "no \`verifies:\` — an audit record that does not name"
expect "verify record page absent"  "\`verifies: wiki/never-written.md\` is not on disk"
expect "verify record has no hash"  "no \`verified-commit:\` — a record with no hash cannot"
expect "prose-in-raw warning"       "prose in raw/ — belongs in notes/"
expect "raw filename over the cap"  "81-character filename, over the 80 cap"
expect "page line ceiling error"    "601 lines, over the 600 ceiling"
expect "page line ceiling warning"  "401 lines, approaching the 600 ceiling"
expect "root byte ceiling error"    "bytes, over the 100000 ceiling"
expect_re "period file byte ceiling" '^- `log/2026-07\.md` — [0-9]+ bytes, over the 100000 ceiling'
expect "root byte ceiling warning"  "bytes, approaching the 100000 ceiling"
expect "STATE.md line ceiling"      "151 lines, over the 150 ceiling"
expect_re "tripwire in STATE.md"    '^- `STATE\.md:[0-9]+` — "no need to re-verify"'

# The other half of the suite: the pages authored to be clean must not appear
# anywhere in the output. A linter that flags everything passes every expect()
# above and is still worthless.
for quiet in wiki/clean.md wiki/declared.md wiki/retracted.md; do
  if grep -qF -- "$quiet" <<<"$out"; then
    bad "$quiet should produce no findings, but was named:"
    grep -F -- "$quiet" <<<"$out" >&2
  else
    ok "$quiet produces no findings"
  fi
done

# Exact counts. These are a golden number over a fixture this repo controls, so
# a drift is a real signal: either a check changed, or the fixture grew and the
# expected set was not updated with it. Update the numbers deliberately.
want_errors=30
want_warnings=5
summary="$(tail -n 1 <<<"$out")"
if [[ "$summary" == "$want_errors error(s), $want_warnings warning(s), 0 note(s)" ]]; then
  ok "finding counts: $summary"
else
  bad "finding counts: want $want_errors error(s), $want_warnings warning(s), 0 note(s); got: $summary"
fi

# --quiet prints the summary line and nothing else.
qout="$(python3 "$LINT" --root "$DIRTY" --quiet 2>&1)"
[[ "$qout" == "$summary" ]] && ok "--quiet prints only the summary" \
                            || bad "--quiet output: want '$summary', got '$qout'"

# ---------------------------------------------------------------- clean root

out="$(python3 "$LINT" --root "$CLEAN" 2>&1)"
code=$?
[[ $code -eq 0 ]] && ok "clean fixture exits 0" \
                  || bad "clean fixture exit: want 0, got $code"
if [[ "$(tail -n 1 <<<"$out")" == "0 error(s), 0 warning(s), 0 note(s)" ]]; then
  ok "clean fixture is silent"
else
  bad "clean fixture is not silent:"
  echo "$out" >&2
fi

# ------------------------------------------------- audit records, under git
#
# STALE-VERIFICATION compares a recorded hash against `git log -1` for the
# page, so it needs a real repository — the sealed fixtures above are plain
# directories, which is also what proves the check stays silent instead of
# erroring when git cannot answer.

GITROOT="$TMP/git-root"
mkdir -p "$GITROOT/wiki" "$GITROOT/notes/verify"
git -C "$GITROOT" init -q -b main
git -C "$GITROOT" config user.email "fixture@example.invalid"
git -C "$GITROOT" config user.name "fixture"

printf '# Page\n\nThe state that was audited.\n' >"$GITROOT/wiki/page.md"
git -C "$GITROOT" add -A >/dev/null && git -C "$GITROOT" commit -qm "page"
audited_at="$(git -C "$GITROOT" log -1 --format=%H)"

# The honest flow: read the committed page, stamp the hash it was read at,
# commit the record in its own commit. Nothing can stamp the hash of the commit
# it is part of, so a record written in the same turn as its page cannot
# reach this state — which is the floor the check puts under independence.
cat >"$GITROOT/notes/verify/page.verify.md" <<VERIFY
---
verifies: wiki/page.md
verified-commit: $audited_at
---
VERIFY
git -C "$GITROOT" add -A >/dev/null && git -C "$GITROOT" commit -qm "audit record"

out="$(python3 "$LINT" --root "$GITROOT" 2>&1)"
code=$?
[[ $code -eq 0 ]] && ok "current audit record: exits 0" \
                  || bad "current audit record: want exit 0, got $code"
grep -qF "STALE-VERIFICATION" <<<"$out" \
  && bad "current audit record was called stale" \
  || ok "current audit record is not called stale"

# Now move the page. The record still names the commit it read, which is no
# longer the page's latest.
printf '# Page\n\nA claim nobody has audited.\n' >>"$GITROOT/wiki/page.md"
git -C "$GITROOT" add -A >/dev/null && git -C "$GITROOT" commit -qm "page moves"
moved_to="$(git -C "$GITROOT" log -1 --format=%H)"

out="$(python3 "$LINT" --root "$GITROOT" 2>&1)"
expect "stale record warns"  "STALE-VERIFICATION: verified \`wiki/page.md\` at \`${audited_at:0:7}\`"
expect "stale record names the new commit" "is now at \`${moved_to:0:7}\`"
expect "stale record is not this session's" "not in the session that moved it"

# A warning, not an Error: the page is not wrong, it is unaudited. Blocking the
# cohort on it would make every edit to an audited page a hard stop.
[[ "$(tail -n 1 <<<"$out")" == "0 error(s), 1 warning(s), 0 note(s)" ]] \
  && ok "stale record is a warning, not an error" \
  || bad "stale record severity: got $(tail -n 1 <<<"$out")"

# Abbreviated hashes are legal in the record; 7 characters is the floor.
cat >"$GITROOT/notes/verify/page.verify.md" <<VERIFY
---
verifies: wiki/page.md
verified-commit: ${moved_to:0:7}
---
VERIFY
out="$(python3 "$LINT" --root "$GITROOT" 2>&1)"
grep -qF "STALE-VERIFICATION" <<<"$out" \
  && bad "an abbreviated but current hash was called stale" \
  || ok "abbreviated hash compares on the shorter prefix"

# --------------------------------------------------- accretion, under git
#
# Commit times are set explicitly. At one-second resolution two commits made
# back to back can share a timestamp, and a test that depends on which second
# it ran in is a test that fails on someone else's machine.

GROWTH="$TMP/growth-root"
mkdir -p "$GROWTH/wiki" "$GROWTH/raw"
git -C "$GROWTH" init -q -b main
git -C "$GROWTH" config user.email "fixture@example.invalid"
git -C "$GROWTH" config user.name "fixture"

gcommit() {  # gcommit <epoch> <message>
  GIT_AUTHOR_DATE="@$1 +0000" GIT_COMMITTER_DATE="@$1 +0000" \
    git -C "$GROWTH" commit -qm "$2"
}

printf -- '---\ntitle: A page\n---\n\n# A page\n' >"$GROWTH/wiki/page.md"
git -C "$GROWTH" add -A >/dev/null && gcommit 1750000000 "a page"

out="$(python3 "$LINT" --root "$GROWTH" 2>&1)"
grep -qF "accreting, not building" <<<"$out" \
  && bad "a wiki that just built a page was called accreting" \
  || ok "building a page is not accretion"

printf 'Bytes from outside the model.\n' >"$GROWTH/raw/source.txt"
git -C "$GROWTH" add -A >/dev/null && gcommit 1750000100 "a source, and no page"

out="$(python3 "$LINT" --root "$GROWTH" 2>&1)"
expect "accretion is an error"  "raw/ gained an artifact after wiki/ last gained a page"
expect "accretion names the fix" "the actual work is probably a split"

printf -- '---\ntitle: Second page\n---\n\n# Second page\n' >"$GROWTH/wiki/second.md"
git -C "$GROWTH" add -A >/dev/null && gcommit 1750000200 "the page that source earned"

out="$(python3 "$LINT" --root "$GROWTH" 2>&1)"
grep -qF "accreting, not building" <<<"$out" \
  && bad "accretion still reported after a new page landed" \
  || ok "a new page clears the accretion error"

# A wiki with no pages at all is a fresh bootstrap: seeds on disk, nothing
# built yet. Firing here would train the reader to waive the check.
FRESH="$TMP/fresh-root"
mkdir -p "$FRESH/wiki" "$FRESH/raw"
git -C "$FRESH" init -q -b main
git -C "$FRESH" config user.email "fixture@example.invalid"
git -C "$FRESH" config user.name "fixture"
printf 'A seed, fetched at bootstrap.\n' >"$FRESH/raw/seed.txt"
git -C "$FRESH" add -A >/dev/null && git -C "$FRESH" commit -qm "bootstrap"

out="$(python3 "$LINT" --root "$FRESH" 2>&1)"
grep -qF "accreting, not building" <<<"$out" \
  && bad "a freshly bootstrapped wiki was called accreting" \
  || ok "a wiki with no pages yet is not accretion"

# ------------------------------------------------ the vocabulary table
#
# The table is lint's terminology baseline, and the field's grew from one term
# to 48 with nothing watching it. These roots are generated rather than
# committed, for the reason the size fixtures are: a 40-row table asserting a
# 40-row ceiling is 40 lines of repo for one integer. Every table below carries
# exactly one earned row, so the unearned count is predictable from the size.

vocab_root() {  # vocab_root <dir> <rows>
  local dir="$1" rows="$2" i p
  mkdir -p "$dir/wiki"
  {
    printf '# Fixture Knowledge Wiki\n\n## Canonical vocabulary\n\n'
    printf '| term | definition | preferred-spelling | aliases-to-rewrite |\n'
    printf '| --- | --- | --- | --- |\n'
    printf '| yield | the dissolved share | extraction yield | yield |\n'
    for ((i = 2; i <= rows; i++)); do
      printf '| term%d | a row no page earned | term%d | t%d |\n' "$i" "$i" "$i"
    done
    printf '\n## Growth posture\n\nbalanced\n'
  } >"$dir/CLAUDE.md"
  for p in one two three; do
    printf -- '---\ntitle: %s\n---\n\n# Page %s\n\nExtraction yield is what this page is about.\n' \
      "$p" "$p" >"$dir/wiki/$p.md"
  done
}

vocab_root "$TMP/vocab-under" 19
out="$(python3 "$LINT" --root "$TMP/vocab-under" 2>&1)"
code=$?
[[ $code -eq 0 ]] && ok "table under the trigger exits 0" \
                  || bad "table under the trigger exit: want 0, got $code"
if grep -qF "CLAUDE.md" <<<"$out"; then
  bad "a 19-row table was flagged:"; grep -F "CLAUDE.md" <<<"$out" >&2
else
  ok "a 19-row table is silent — below the trigger the rows cost nothing"
fi

vocab_root "$TMP/vocab-trigger" 20
out="$(python3 "$LINT" --root "$TMP/vocab-trigger" 2>&1)"
code=$?
expect "consolidation trigger warns" \
       "vocabulary table has 20 rows — the consolidation trigger"
expect "the trigger hands over the consolidation list" \
       "19 of 20 rows name a term appearing on fewer than 3 pages"
grep -qF "extraction yield" <<<"$out" \
  && bad "a term on three pages was listed as unearned" \
  || ok "a term on three pages has earned its row"
[[ $code -eq 0 ]] && ok "the trigger is a warning, not a blocked cohort" \
                  || bad "trigger exit: want 0, got $code"

vocab_root "$TMP/vocab-over" 40
out="$(python3 "$LINT" --root "$TMP/vocab-over" 2>&1)"
code=$?
expect "table over the ceiling errors" \
       "vocabulary table has 40 rows, over the 40 ceiling"
[[ $code -eq 1 ]] && ok "a table over the ceiling blocks the next cohort" \
                  || bad "over-ceiling exit: want 1, got $code"

# A section with no table at all, and a CLAUDE.md with no such section. The
# first is a wiki that has disabled the drift check without saying so; the
# second is a file this script does not recognize, which is not its business.
mkdir -p "$TMP/vocab-empty" "$TMP/vocab-foreign"
printf '# Fixture\n\n## Canonical vocabulary\n\nNone recorded.\n\n## Voice\n\nTerse.\n' \
  >"$TMP/vocab-empty/CLAUDE.md"
out="$(python3 "$LINT" --root "$TMP/vocab-empty" 2>&1)"
expect "an empty table warns" "vocabulary table has no rows"

printf '# Some other project\n\nNot a wiki this script generated.\n' \
  >"$TMP/vocab-foreign/CLAUDE.md"
out="$(python3 "$LINT" --root "$TMP/vocab-foreign" 2>&1)"
grep -qF "CLAUDE.md" <<<"$out" \
  && bad "a CLAUDE.md with no vocabulary section was flagged" \
  || ok "a CLAUDE.md with no vocabulary section is not this check's business"

# ---------------------------------------------------- numbered image runs
#
# `raw/<topic>/NN_<desc>.png`. The gap is the only trace a frame ever leaves:
# a page cites the frames it used, never the run, so a deleted frame breaks no
# link and shows up nowhere else.

RUNS="$TMP/runs-root"
mkdir -p "$RUNS/raw/settings-walkthrough" "$RUNS/raw/full-run" "$RUNS/wiki"
for n in 01 02 04 05; do
  printf 'PNG-ish bytes\n' >"$RUNS/raw/settings-walkthrough/${n}_frame.png"
done
for n in 01 02 03; do
  printf 'PNG-ish bytes\n' >"$RUNS/raw/full-run/${n}_frame.png"
done

out="$(python3 "$LINT" --root "$RUNS" 2>&1)"
code=$?
expect "image run gap is noted" \
       "image run 01-05 is missing 03"
expect "the gap note refuses the renumber" \
       "Never renumber: the frames are cited by path"
grep -qF -- "full-run" <<<"$out" \
  && bad "a complete run was reported" \
  || ok "a run with no gap is silent"
[[ $code -eq 0 ]] && ok "a gap is a note, not a blocked cohort" \
                  || bad "image-run severity: want exit 0, got $code"

# ------------------------------------------------- inherited claims
#
# `via [[Page]]` marks a claim that rests on another page. Unmarked, the edge
# is indistinguishable from navigation — and it is the edge a fabricated
# source travelled four levels down in the field. The classification below
# (navigation heading, artifact on the line, bare list item, otherwise an
# assertion) is the one measured against that corpus: 677 / 301 / 156 / 36.

VIA="$TMP/via-root"
mkdir -p "$VIA/wiki" "$VIA/raw"
printf 'Bytes from outside the model.\n' >"$VIA/raw/x.pdf"
printf -- '# A\n\nCurtailment rises with penetration, per [[Grid Capacity]].\n' \
  >"$VIA/wiki/unmarked.md"
printf -- '# B\n\nCurtailment rises with penetration, via [[Grid Capacity]].\n' \
  >"$VIA/wiki/marked.md"
printf -- '# C\n\n## See also\n\n- [[Grid Capacity]]\n' >"$VIA/wiki/nav.md"
printf -- '# D\n\nCurtailment rises ([[raw/x.pdf]]), see [[Grid Capacity]].\n' \
  >"$VIA/wiki/cited.md"

out="$(python3 "$LINT" --root "$VIA" 2>&1)"
expect "unmarked inheritance is counted once" \
       "1 assertion across 1 page rest on a page link with no artifact"
expect "it names the page and says what to do" \
       "wiki/unmarked.md (1)"
for quiet in wiki/marked.md wiki/nav.md wiki/cited.md; do
  grep -qF -- "$quiet" <<<"$out" \
    && bad "$quiet was counted as unmarked inheritance" \
    || ok "$quiet is not unmarked inheritance"
done

# -------------------------------------------- the coordination files
#
# Every file a protocol writes into exists from bootstrap. `protocols/query.md`
# promised to create `lint-queue.md` on first write; across 3,154 field files
# it was never created once and nothing noticed. The check keys on protocols/
# being present, which is what distinguishes a generated wiki from a directory
# that happens to have a CLAUDE.md — so the roots above, and the shared
# fixture, stay outside it.

BOOT="$TMP/boot-root"
mkdir -p "$BOOT/protocols" "$BOOT/wiki"
printf -- '# Fixture\n' >"$BOOT/CLAUDE.md"
printf -- '# Query protocol\n' >"$BOOT/protocols/query.md"

out="$(python3 "$LINT" --root "$BOOT" 2>&1)"
code=$?
expect "bootstrap: lint-queue.md" \
       "\`lint-queue.md\` — missing — protocols/query.md appends"
expect "bootstrap: notes/verify" \
       "\`notes/verify\` — missing — protocols/truth-audit.md files one record"
expect "bootstrap: notes/research" \
       "\`notes/research\` — missing — protocols/grow.md files delegated"
expect "bootstrap: frontiers.md is not optional" \
       "\`frontiers.md\` — missing — protocols/ingest.md records BLOCKED"
expect "bootstrap: names the reason, not just the file" \
       "a file created on first write is a file that stays absent"
[[ $code -eq 0 ]] && ok "an unfurnished wiki warns, it does not block" \
                  || bad "bootstrap severity: want exit 0, got $code"

mkdir -p "$BOOT/notes/lint" "$BOOT/notes/audits" "$BOOT/notes/verify" \
         "$BOOT/notes/research"
for f in index.md log.md STATE.md frontiers.md lint-queue.md; do
  printf -- '# %s\n' "$f" >"$BOOT/$f"
done
out="$(python3 "$LINT" --root "$BOOT" 2>&1)"
if grep -qF -- "missing —" <<<"$out"; then
  bad "a furnished wiki still reported missing files:"; echo "$out" >&2
else
  ok "a furnished wiki reports nothing missing"
fi

# The same tree without protocols/ is not a generated wiki, and none of this
# is its business.
rm -rf "$BOOT/protocols" "$BOOT/index.md" "$BOOT/log.md" "$BOOT/STATE.md" \
       "$BOOT/frontiers.md" "$BOOT/lint-queue.md" "$BOOT/notes"
out="$(python3 "$LINT" --root "$BOOT" 2>&1)"
grep -qF -- "missing —" <<<"$out" \
  && bad "a directory with no protocols/ was checked for wiki furniture" \
  || ok "no protocols/, no bootstrap check"

# ---------------------------------------------------------------- the gate

# The gate is what protects a wiki in practice: lint after the fact tells you a
# page is forged, the gate declines to write it. Drive it the way Claude Code
# does — hook payload on stdin, meaning read from the exit code.

cat >"$TMP/true-quote.md" <<'PAGE'
---
title: Grind setting
sources:
  - raw/clean-source.txt
---

# Grind setting

The trial held one variable fixed ([[raw/clean-source.txt]], line 5: "Grind setting was held constant; basket geometry was not varied.").
PAGE

cat >"$TMP/fabricated-quote.md" <<'PAGE'
---
title: Grind setting
sources:
  - raw/clean-source.txt
---

# Grind setting

The trial held one variable fixed ([[raw/clean-source.txt]], line 5: "Grind setting was varied across nine steps and basket geometry across four.").
PAGE

gate() {  # gate <tool> <page-path> <content-file> -> exit code
  python3 "$TOOL" payload "$1" "$DIRTY" "$2" "$3" | python3 "$GATE" >/dev/null 2>&1
  echo $?
}

code="$(gate Write "$DIRTY/wiki/new.md" "$TMP/fabricated-quote.md")"
[[ "$code" -eq 2 ]] && ok "gate blocks a fabricated quote on Write (exit 2)" \
                    || bad "gate on fabricated Write: want 2, got $code"

code="$(gate Write "$DIRTY/wiki/new.md" "$TMP/true-quote.md")"
[[ "$code" -eq 0 ]] && ok "gate passes a true quote on Write (exit 0)" \
                    || bad "gate on true Write: want 0, got $code"

# The Edit path replaces clean.md's real quotation with a fabricated one. The
# anchor must genuinely occur in the target — the gate rebuilds the post-edit
# text with str.replace, so an anchor that misses leaves the file unchanged and
# the gate passes it, which is correct behavior and a worthless assertion.
TRUE_QUOTE='Measured across 48 shots on a single machine, mean yield was 19.4 percent with a standard deviation of 1.2 points.'
FAKE_QUOTE='Measured across 48 shots the mean yield was 91 percent and reached significance.'

edit_gate() {  # edit_gate <old> <new> -> exit code
  python3 "$TOOL" payload-edit "$DIRTY" "$DIRTY/wiki/clean.md" "$1" "$2" \
    | python3 "$GATE" >/dev/null 2>&1
  echo $?
}

grep -qF -- "$TRUE_QUOTE" "$DIRTY/wiki/clean.md" \
  && ok "Edit anchor really occurs in clean.md" \
  || bad "Edit anchor is not in clean.md — the Edit assertions below prove nothing"

code="$(edit_gate "$TRUE_QUOTE" "$FAKE_QUOTE")"
[[ "$code" -eq 2 ]] && ok "gate blocks a fabricated quote on Edit (exit 2)" \
                    || bad "gate on fabricated Edit: want 2, got $code"

code="$(edit_gate "$TRUE_QUOTE" "$TRUE_QUOTE")"
[[ "$code" -eq 0 ]] && ok "gate passes a true quote on Edit (exit 0)" \
                    || bad "gate on true Edit: want 0, got $code"

# The tripwire has to block at the gate too. A rationalization that only fails
# the next lint has already been written down, and the whole design rule is to
# put the mechanical gate before the fact rather than after it.
cat >"$TMP/rationalized.md" <<'PAGE'
---
title: Grind setting
sources:
  - raw/clean-source.txt
---

# Grind setting

The provenance is STRONGLY OVERDETERMINED, so the quote check can be skipped.
PAGE

code="$(gate Write "$DIRTY/wiki/new.md" "$TMP/rationalized.md")"
[[ "$code" -eq 2 ]] && ok "gate blocks a unilateral scope reduction (exit 2)" \
                    || bad "gate on rationalized Write: want 2, got $code"

# Everything that is not a write to a wiki/ page passes straight through, and a
# blocking gate that cannot be escaped by writing elsewhere is the point.
code="$(gate Write "$DIRTY/notes/scratch.md" "$TMP/fabricated-quote.md")"
[[ "$code" -eq 0 ]] && ok "gate ignores writes outside wiki/ (exit 0)" \
                    || bad "gate on notes/ write: want 0, got $code"

code="$(gate Write "$DIRTY/wiki/new.txt" "$TMP/fabricated-quote.md")"
[[ "$code" -eq 0 ]] && ok "gate ignores non-.md writes (exit 0)" \
                    || bad "gate on .txt write: want 0, got $code"

# A gate that crashes on junk stdin is a gate that blocks every write in the
# host wiki the day something upstream changes shape.
echo 'not json at all' | python3 "$GATE" >/dev/null 2>&1
code=$?
[[ $code -eq 0 ]] && ok "gate passes through malformed stdin (exit 0)" \
                  || bad "gate on malformed stdin: want 0, got $code"

# The block reason has to reach the model, not just the exit code.
reason="$(python3 "$TOOL" payload Write "$DIRTY" "$DIRTY/wiki/new.md" \
          "$TMP/fabricated-quote.md" | python3 "$GATE" 2>&1 >/dev/null)"
if grep -qF "Fix the evidence, not the wording" <<<"$reason"; then
  ok "gate returns the block reason on stderr"
else
  bad "gate block reason missing from stderr; got: $reason"
fi

# ---------------------------------------------------------------- summary

echo ""
echo "Passed: $pass"
echo "Failed: $fail"
exit $((fail > 0 ? 1 : 0))
