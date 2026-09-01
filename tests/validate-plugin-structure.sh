#!/usr/bin/env bash
# Structural validator for the wyndam plugin.
# Exits non-zero on any structural error. Prints what's missing/malformed.
#
# Run from repo root:  bash tests/validate-plugin-structure.sh
#
# Requires: python3 with PyYAML (no yq dependency). Uses .venv/bin/python3 when
# present; create it with: python3 -m venv .venv && .venv/bin/python3 -m pip install pyyaml
# Keep the required_refs list in sync with SKILL.md's "Reference files" table,
# which is the live list. (The 2026-05-13 plan under docs/superpowers/ records
# the original 12 and is history, not a spec — do not sync against it.)

set -uo pipefail

errors=0
warnings=0

repo_root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$repo_root"

# Preflight: python3 with PyYAML. Prefer the repo-local venv, fall back to PATH.
if [[ -x .venv/bin/python3 ]]; then
  PY=.venv/bin/python3
else
  command -v python3 >/dev/null || { echo "ERROR: python3 required" >&2; exit 2; }
  PY=python3
fi
"$PY" -c "import yaml" 2>/dev/null || {
  echo "ERROR: PyYAML required. Create the repo-local venv:" >&2
  echo "       python3 -m venv .venv && .venv/bin/python3 -m pip install pyyaml" >&2
  exit 2
}

err() { echo "ERROR: $*" >&2; errors=$((errors + 1)); }
warn() { echo "WARN:  $*" >&2; warnings=$((warnings + 1)); }
ok() { echo "OK:    $*"; }

# Check 1: plugin.json exists and parses
if [[ ! -f .claude-plugin/plugin.json ]]; then
  err ".claude-plugin/plugin.json missing"
else
  if ! "$PY" -c "import json,sys; json.load(open('.claude-plugin/plugin.json'))" 2>/dev/null; then
    err ".claude-plugin/plugin.json does not parse as JSON"
  else
    ok "plugin.json parses"
  fi
fi

# Check 2: skills/ directory exists
if [[ ! -d skills ]]; then
  err "skills/ directory missing"
fi

# Check 3: skills/forging-knowledge-wiki/ exists
skill_dir="skills/forging-knowledge-wiki"
if [[ ! -d "$skill_dir" ]]; then
  err "$skill_dir/ missing"
fi

# Check 4: SKILL.md exists with valid frontmatter
skill_md="$skill_dir/SKILL.md"
if [[ ! -f "$skill_md" ]]; then
  err "$skill_md missing"
else
  # Extract frontmatter (between first two --- lines)
  fm=$(awk '/^---$/{c++; if(c==2) exit; next} c==1' "$skill_md")
  if [[ -z "$fm" ]]; then
    err "$skill_md has no YAML frontmatter"
  else
    # Parse with python-yaml shim
    parsed=$("$PY" -c "
import sys, yaml
try:
    fm = yaml.safe_load(sys.stdin)
except yaml.YAMLError as e:
    print(f'PARSE_ERROR: {e}', file=sys.stderr)
    sys.exit(1)
if not isinstance(fm, dict):
    print('NOT_DICT', file=sys.stderr); sys.exit(1)
name = fm.get('name', '')
desc = fm.get('description', '')
if not name:
    print('MISSING_NAME', file=sys.stderr); sys.exit(1)
if len(name) > 64:
    print(f'NAME_TOO_LONG: {len(name)}', file=sys.stderr); sys.exit(1)
import re
if not re.fullmatch(r'[a-z0-9-]+', name):
    print(f'NAME_INVALID_CHARS: {name}', file=sys.stderr); sys.exit(1)
for w in ('anthropic', 'claude'):
    if w in name:
        print(f'NAME_RESERVED_WORD: {w}', file=sys.stderr); sys.exit(1)
if not desc:
    print('MISSING_DESCRIPTION', file=sys.stderr); sys.exit(1)
if len(desc) > 1024:
    print(f'DESC_TOO_LONG: {len(desc)}', file=sys.stderr); sys.exit(1)
print('OK')
" <<<"$fm" 2>&1)
    if [[ "$parsed" == "OK" ]]; then
      ok "SKILL.md frontmatter valid"
    else
      err "SKILL.md frontmatter: $parsed"
    fi
  fi
fi

# Check 5: All required reference files exist
required_refs=(
  "protocol-evidence.md"
  "source-discrimination.md"
  "page-type-packs.md"
  "domain-tuning-interview.md"
  "schema-template.md"
  "protocol-ingest.md"
  "protocol-grow.md"
  "protocol-lint.md"
  "protocol-truth-audit.md"
  "protocol-query.md"
  "protocol-page-types.md"
  "protocol-session.md"
  "protocol-source-quality.md"
  "obsidian-conventions.md"
  "seed-research-techniques.md"
)
for ref in "${required_refs[@]}"; do
  path="$skill_dir/references/$ref"
  if [[ ! -f "$path" ]]; then
    err "missing reference: $path"
  else
    # Check 6: TOC required if >100 lines
    lines=$(awk 'END{print NR}' "$path")
    if (( lines > 100 )) && ! grep -q '^## Contents' "$path"; then
      err "$path is $lines lines but has no '## Contents' TOC"
    else
      ok "$ref ($lines lines)"
    fi
  fi
done

# Check 7: SKILL.md links to references resolve
if [[ -f "$skill_md" ]]; then
  while IFS= read -r ref; do
    target="$skill_dir/$ref"
    if [[ ! -f "$target" ]]; then
      err "SKILL.md links to missing file: $ref"
    fi
  done < <(grep -oE 'references/[a-z0-9-]+\.md' "$skill_md" | sort -u)
fi

# Check 8: the assembled-length band is still the arithmetic of the recipe
#
# `protocol-source-quality.md` states one `assembled length:` band, and that
# number is a checksum on the assembly rather than a style target — so it rots
# the moment `source-discrimination.md` grows a catalog or a Part. This
# recomputes it from the section line counts and fails when the declared band
# no longer brackets what the recipe would actually produce. The file carried
# two disagreeing numbers (150-250 and 200-350) while generating at 446; this
# is what stops that from happening again quietly.
band=$("$PY" - "$skill_dir" <<'PY' 2>&1
import re, sys
from pathlib import Path

TOC = 12          # one TOC line per injected section, regenerated at step 6
SLACK = 60        # how much wider than the true interval the band may be

ref = Path(sys.argv[1]) / "references"
sd = (ref / "source-discrimination.md").read_text().splitlines()
psq = (ref / "protocol-source-quality.md").read_text()


heads = [(len(m.group(1)), m.group(2).strip(), i)
         for i, ln in enumerate(sd) if (m := re.match(r"^(#{1,6}) (.+)", ln))]


def span(j):
    """Lines from heading j through the line before the next heading at its own
    level or shallower."""
    lvl, _, start = heads[j]
    for lvl2, _, s2 in heads[j + 1:]:
        if lvl2 <= lvl:
            return s2 - start
    return len(sd) - start


def children(prefix):
    """(title, size) for the H3s inside the H2 whose title starts with prefix.
    Found by position, not by name, so renaming a catalog does not silently
    drop it from the arithmetic."""
    top = next((j for j, (lvl, t, _) in enumerate(heads)
                if lvl == 2 and t.startswith(prefix)), None)
    if top is None:
        sys.exit("no `## %s...` in source-discrimination.md" % prefix)
    out = []
    for j in range(top + 1, len(heads)):
        if heads[j][0] <= 2:
            break
        if heads[j][0] == 3:
            out.append((heads[j][1], span(j)))
    return out


universal = sum(span(j) for j, (lvl, t, _) in enumerate(heads) if lvl == 2
                and (t == "The tiering model" or re.match(r"Part [1456] ", t)))
part2 = children("Part 2")
part3 = children("Part 3")
part3_always = [s for t, s in part3 if re.search(r"AI slop|Bad-faith", t)]

body = psq.split("## TEMPLATE START", 1)[1].split("## TEMPLATE END", 1)[0]
skeleton = sum(1 for ln in body.splitlines()
               if not ln.startswith("~~~~") and "<!-- INJECT" not in ln)

fixed = skeleton + universal + 4        # +4: the Part 2 and Part 3 wrappers
lo = fixed + min(s for _, s in part2) + sum(part3_always)
hi = fixed + sum(s for _, s in part2) + sum(s for _, s in part3) + TOC

m = re.search(r"assembled length: (\d+)-(\d+) lines", psq)
if not m:
    sys.exit("no `assembled length: N-M lines` statement in "
             "protocol-source-quality.md")
dlo, dhi = int(m.group(1)), int(m.group(2))
if dlo > lo + TOC or dhi < hi:
    sys.exit("declared %d-%d does not bracket the computed %d-%d — recompute "
             "the band from the section line counts" % (dlo, dhi, lo, hi))
if (dhi - dlo) - (hi - lo) > SLACK:
    sys.exit("declared %d-%d is %d lines wider than the computed %d-%d — a band "
             "that loose checks nothing" % (dlo, dhi, (dhi - dlo) - (hi - lo),
                                            lo, hi))
print("assembled length: declared %d-%d, computed %d-%d" % (dlo, dhi, lo, hi))
PY
)
if [[ $? -eq 0 ]]; then ok "$band"; else err "$band"; fi

# Summary
echo ""
echo "Errors:   $errors"
echo "Warnings: $warnings"
exit $((errors > 0 ? 1 : 0))
