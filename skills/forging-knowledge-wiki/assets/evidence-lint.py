#!/usr/bin/env python3
"""Mechanical enforcement of the evidence contract (protocols/evidence.md).

Copied verbatim into <wiki>/scripts/evidence-lint.py at generation — no
substitution markers, nothing domain-specific. Standard library only.

    python3 scripts/evidence-lint.py [--root .] [--quiet]

Exit 0 when there are no Errors, 1 when there are. protocols/lint.md invokes
this rather than describing the checks: a check described in prose is a check
that runs when the model feels like it.

Checks, by the precondition each one enforces:

  P1  sources: paths exist, are non-empty, are not .md, and are never notes/
  P1  every raw/*.md has a non-.md sibling artifact  (ungrounded-raw)
  --  a raw/ artifact's filename fits the cap a citation has to carry
  --  a numbered image run under raw/<topic>/ has no gap in its frames
  P1  every [[raw/...]] resolves by full path, never by basename guess
  P2  every cited artifact has a .prov.yml whose bytes + sha256 match now
  P3  every quoted string attributed to [[raw/X]] appears in X's text layer
  P3  every line locus resolves inside that text layer
  P6  a page making a negative or closing claim carries "## Search declared"
  --  no NEEDS-FETCH / NEEDS-ARTIFACT marker survives in a shipped page
  --  no unilateral scope reduction, in a page or in the log  (tripwire)
  --  size ceilings, blocking, in every posture — including STATE.md's 150 lines
  --  log.md holds periods, not entries; entries live in log/YYYY-MM.md
  --  a struck claim carries a `## Retracted` entry naming the artifact that
      falsified it and the downstream sweep it triggered
  --  raw/ has not gained artifacts since wiki/ last gained a page (accretion)
  --  the CLAUDE.md vocabulary table is still a lint baseline: 20 rows fires
      the consolidation trigger, and a row is earned at 3 pages
  --  every coordination file the protocols write into exists  (bootstrap)
  --  a claim resting on another page says so: `via [[Page]]`, not a bare link
  --  every notes/verify/*.verify.md names a real page and the commit it read
      it at; a page that moved since is a STALE-VERIFICATION  (truth-audit.md)
"""

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

PAGE_WARN_LINES, PAGE_ERROR_LINES = 400, 600
ROOT_WARN_BYTES, ROOT_ERROR_BYTES = 50_000, 100_000
# STATE.md's spec is "at most 150 lines", so 151 is the first failure — hence
# the strict comparison, unlike the page ceilings which are stated as "Error at".
STATE_ERROR_LINES = 150
# The vocabulary table launched at one term in the field and reached 48. The
# trigger is where consolidation is due; the ceiling is where the table has
# stopped being a baseline lint can hold pages against.
VOCAB_TRIGGER_ROWS, VOCAB_ERROR_ROWS, VOCAB_MIN_PAGES = 20, 40, 3
# Basename, not path: a [[raw/...]] citation carries the basename, and in the
# field it reached 269 characters — within sight of the 255-byte limit most
# filesystems impose, and long enough that nearly every cohort wrote its own
# defensive length check.
RAW_NAME_CAP = 80
# `raw/<topic>/NN_<desc>.png` — the field's own convention for image evidence,
# arrived at twice independently. The number is capture order.
FRAME_RE = re.compile(r"^(\d{2,})_")
# Derived support: `via [[Page]]` marks a claim inherited from another page,
# which an unmarked wikilink cannot be told apart from navigation.
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:\|[^\]]*)?\]\]")
VIA_RE = re.compile(r"\bvia\s+\[\[")
HEADING_RE = re.compile(r"^#{2,6}\s+(.*)")
NAV_HEADING_RE = re.compile(r"see also|related|backlink|cross-page|"
                            r"further reading|index|contents|navigation|links$",
                            re.I)
LIST_ITEM_RE = re.compile(r"^\s*[-*+]\s|^\s*\d+[.)]\s")
SENTENCE_RE = re.compile(r"[.!?](\s|$)")
ROOT_FILES = ("index.md", "log.md", "frontiers.md", "CLAUDE.md", "STATE.md")
TEXT_SUFFIXES = {".txt", ".md", ".html", ".htm", ".csv", ".json", ".xml"}
MIN_QUOTE_LEN = 25
QUOTE_RE = re.compile(r'"([^"\n]{%d,})"|“([^”\n]{%d,})”'
                      % (MIN_QUOTE_LEN, MIN_QUOTE_LEN))
RAWLINK_RE = re.compile(r"\[\[(raw/[^\]|#]+)")
ANYLINK_RE = re.compile(r"\[\[((?:raw|notes)/[^\]|#]+)")
LOCUS_RE = re.compile(r"\bline[s]?\s+(\d+)(?:\s*-\s*(\d+))?", re.I)
NEGATION_RE = re.compile(
    r"\b(no evidence (?:that|for|of)|ruled out|is retired|has been retired|"
    r"adequately covered|question is resolved|nothing supports)\b", re.I)
MARKER_RE = re.compile(r"\bNEEDS-(?:FETCH|ARTIFACT)\b")
# The anti-rationalization tripwire. Under pressure to skip expensive
# verification the failure is not refusal — it is narrating a reason the work
# was already done. These are the observed tells.
#
# Every phrase here is multi-word and specific on purpose. A tripwire that
# fires on ordinary prose gets waived, and a waived check is worse than no
# check: it teaches that findings from this script are negotiable. Better to
# miss a novel phrasing than to cry wolf on a real page — which is why bare
# "already done" is NOT on the list and "audit already" is.
RATIONALIZATION_RE = re.compile(
    r"\b(overdetermined|audit already|already audited|already verified|"
    r"can be skipped|safe to skip|skipp?(?:ing)? the audit|"
    r"no need to (?:re-?verify|re-?check|check again))\b", re.I)
# Deliberately excludes CLAUDE.md, which carries the banned list itself under
# "When you want to skip a step" — adding it here makes the rule flag its own
# statement of the rule on every run.
RATIONALIZATION_FILES = ("log.md", "frontiers.md", "STATE.md")
SHORT_HASH = 7
# `log.md` is the period index; the entries live in log/YYYY-MM.md. An entry
# found in the index is the wiki appending where it should be listing.
LOG_ENTRY_RE = re.compile(r"^##\s*\[\d{4}-\d{2}-\d{2}")
# A retraction strikes the claim in place and files a ledger line under
# `## Retracted`. `~~~~` is a fence, not a strike, hence the negative lookahead.
VOCAB_SECTION_RE = re.compile(
    r"^##\s+Canonical vocabulary\s*$(.*?)(?=^##\s|\Z)", re.M | re.S)
TABLE_RULE_RE = re.compile(r"^:?-{2,}:?$")
STRIKE_RE = re.compile(r"~~(?!~)[^~\n]+~~")
RETRACTED_HEAD_RE = re.compile(r"^##\s+Retracted\s*$", re.M)
SWEEP_RE = re.compile(r"\bswept\b", re.I)


class Report:
    """Always emits all three severity headers, even when empty — a check that
    produces no evidence of having run is indistinguishable from one that
    never ran."""

    def __init__(self):
        self.errors, self.warnings, self.notes = [], [], []

    def error(self, where, msg):
        self.errors.append((where, msg))

    def warn(self, where, msg):
        self.warnings.append((where, msg))

    def note(self, where, msg):
        self.notes.append((where, msg))

    def render(self):
        out = []
        for title, items in (("Errors (must-fix)", self.errors),
                             ("Warnings (should-fix)", self.warnings),
                             ("Notes (consider)", self.notes)):
            out.append("### %s\n" % title)
            if items:
                out.extend("- `%s` — %s" % (w, m) for w, m in items)
            else:
                out.append("- none")
            out.append("")
        out.append("%d error(s), %d warning(s), %d note(s)"
                   % (len(self.errors), len(self.warnings), len(self.notes)))
        return "\n".join(out)


def frontmatter(text):
    """Minimal YAML front-matter reader. Returns {key: [values]} for the keys
    this script cares about; deliberately not a YAML parser."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fields, key = {}, None
    for line in text[3:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^\S+\s*:", line):
            key, _, rest = line.partition(":")
            key = key.strip()
            fields[key] = []
            rest = rest.strip()
            if rest:
                inner = rest[1:-1] if rest.startswith("[") else rest
                fields[key] += [v.strip().strip("\"'") for v in inner.split(",")
                                if v.strip()]
        elif key and line.lstrip().startswith("-"):
            fields[key].append(line.lstrip()[1:].strip().strip("\"'"))
    return fields


def cited_path(value):
    """`[[raw/x.pdf]]`, `"raw/x.pdf"`, `raw/x.pdf` all name the same path."""
    v = value.strip().strip("\"'")
    m = re.match(r"\[\[([^\]|#]+)", v)
    return (m.group(1) if m else v).strip()


def normalize(s):
    """Collapse whitespace runs so a quote that wrapped across lines in the
    extracted text still matches. Everything else stays byte-exact."""
    return re.sub(r"\s+", " ", s).strip()


def text_layer(root, artifact):
    """The readable form of an artifact: itself if it is text, else its
    deterministic extract (X.pdf.txt, then X.txt)."""
    p = root / artifact
    if p.suffix.lower() in TEXT_SUFFIXES:
        return p if p.is_file() else None
    for cand in (p.with_suffix(p.suffix + ".txt"), p.with_suffix(".txt")):
        if cand.is_file():
            return cand
    return None


_CACHE = {}


def read(p):
    if p not in _CACHE:
        try:
            _CACHE[p] = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            _CACHE[p] = ""
    return _CACHE[p]


def log_periods(root):
    """`log/YYYY-MM.md` — where the entries live once the log rotates. The size
    ceiling and the tripwire both follow them here: a rotation that moved the
    entries out from under either check would be a blind spot, not a fix."""
    return sorted(p.relative_to(root) for p in (root / "log").glob("*.md"))


def check_sizes(root, rep):
    for page in sorted((root / "wiki").rglob("*.md")):
        n = len(read(page).splitlines())
        rel = page.relative_to(root)
        if n >= PAGE_ERROR_LINES:
            rep.error(rel, "%d lines, over the %d ceiling — blocks the next "
                           "cohort; split along existing H2s"
                      % (n, PAGE_ERROR_LINES))
        elif n >= PAGE_WARN_LINES:
            rep.warn(rel, "%d lines, approaching the %d ceiling"
                     % (n, PAGE_ERROR_LINES))
    for name in list(ROOT_FILES) + log_periods(root):
        f = root / name
        if not f.is_file():
            continue
        size = f.stat().st_size
        if size >= ROOT_ERROR_BYTES:
            rep.error(name, "%d bytes, over the %d ceiling — rotate or "
                            "regenerate" % (size, ROOT_ERROR_BYTES))
        elif size >= ROOT_WARN_BYTES:
            rep.warn(name, "%d bytes, approaching the %d ceiling"
                     % (size, ROOT_ERROR_BYTES))
    state = root / "STATE.md"
    if state.is_file():
        n = len(read(state).splitlines())
        if n > STATE_ERROR_LINES:
            rep.error("STATE.md",
                      "%d lines, over the %d ceiling — STATE.md is overwritten, "
                      "not appended to; cut what the next session will not read"
                      % (n, STATE_ERROR_LINES))


def check_ungrounded_raw(root, rep):
    raw = root / "raw"
    for md in sorted(raw.rglob("*.md")):
        stem = md.with_suffix("")
        siblings = [s for s in stem.parent.glob(stem.name + ".*")
                    if s.suffix.lower() != ".md" and s.suffix != ".yml"]
        rel = md.relative_to(root)
        if siblings:
            rep.warn(rel, "prose in raw/ — belongs in notes/; the artifact "
                          "beside it is what may be cited")
        else:
            rep.error(rel, "UNGROUNDED: no non-.md sibling artifact. If you "
                           "wrote it, it is not raw")


BOOTSTRAP_PATHS = {
    "index.md": "protocols/session.md regenerates it from page frontmatter",
    "log.md": "the period index protocols/session.md and lint.md read",
    "STATE.md": "protocols/session.md rewrites it at every close",
    "frontiers.md": "protocols/ingest.md records BLOCKED sources in it and "
                    "protocols/evidence.md queues NEEDS-ARTIFACT there",
    "lint-queue.md": "protocols/query.md appends query-surfaced findings to it",
    "notes/lint": "protocols/lint.md files a report here every run",
    "notes/research": "protocols/grow.md files delegated research reports here, "
                      "negative searches included",
    "notes/audits": "protocols/truth-audit.md files its batch report here",
    "notes/verify": "protocols/truth-audit.md files one record per audited page",
}


def check_image_runs(root, rep):
    """Numbered image runs under `raw/<topic>/`.

    A run's numbers are its capture order, and the order is part of what the
    frames are evidence of. Nothing else in the tree records that a frame
    existed: a document that vanishes leaves a dangling citation, while a
    deleted frame leaves nothing at all, because the pages cite the frames
    they used and never the run. The gap is the only trace, so it is reported
    — as a Note, since a dropped capture and a withdrawn frame are both
    legitimate and only the log can say which happened here.
    """
    for d in sorted(p for p in (root / "raw").rglob("*") if p.is_dir()):
        nums = sorted({int(m.group(1)) for f in d.iterdir() if f.is_file()
                       and (m := FRAME_RE.match(f.name))})
        if len(nums) < 2:
            continue
        missing = [n for n in range(nums[0], nums[-1] + 1) if n not in nums]
        if missing:
            rep.note(d.relative_to(root),
                     "image run %02d-%02d is missing %s — a failed capture and "
                     "a withdrawn frame look identical here, so say which in "
                     "the log. Never renumber: the frames are cited by path"
                     % (nums[0], nums[-1],
                        ", ".join("%02d" % n for n in missing[:8])))


def check_inheritance(root, rep):
    """Claims that rest on another page without saying so.

    A wikilink in an assertion is either navigation or inherited support, and
    markdown cannot tell them apart — so the convention marks the second kind
    `via [[Page]]`. Unmarked, the edge is invisible, and it is the edge that
    matters: in the field a fabricated source reached four levels deep because
    level-3 pages inherited the phrasing without re-citing anything, and the
    correction swept only the citers.

    Measured against the deployed field wiki before this check was written:
    677 lines of this shape across 68 of its 70 pages, against 301 links under
    navigation headings and 156 on lines that also cite an artifact. Hence the
    classification here, and hence one aggregate finding rather than 677 — a
    report nobody can read is a report nobody reads.

    A line carrying any `via [[…]]` counts as marked. Which link on the line
    it marked is judgment, and this check does not pretend to have it.
    """
    per_page = {}
    for page in sorted((root / "wiki").rglob("*.md")):
        heading, n = "", 0
        for line in read(page).splitlines():
            m = HEADING_RE.match(line)
            if m:
                heading = m.group(1)
                continue
            links = LINK_RE.findall(line)
            pages = [l for l in links if not l.startswith(("raw/", "notes/"))]
            if not pages or NAV_HEADING_RE.search(heading):
                continue
            if any(l.startswith("raw/") for l in links) or VIA_RE.search(line):
                continue
            if LIST_ITEM_RE.match(line) and not SENTENCE_RE.search(line):
                continue
            n += 1
        if n:
            per_page[page.relative_to(root)] = n
    if not per_page:
        return
    worst = sorted(per_page.items(), key=lambda kv: -kv[1])
    rep.warn("wiki/", "%d assertion%s across %d page%s rest on a page link "
                      "with no artifact and no `via` — mark inherited claims "
                      "`via [[Page]]` or cite the artifact. Worst: %s"
             % (sum(per_page.values()), "" if sum(per_page.values()) == 1
                else "s", len(per_page), "" if len(per_page) == 1 else "s",
                ", ".join("%s (%d)" % (p, n) for p, n in worst[:5])))


def check_bootstrap(root, rep):
    """The coordination files the protocols write into, present from the start.

    "Create it if missing" is how a file comes never to exist: the branch is
    taken only by a session that got far enough to need it, and every session
    before that one leaves no trace of the gap. `protocols/query.md` promised
    to append to `lint-queue.md` that way; across 3,154 field files it was
    never created once, and nothing ever noticed it was not there.

    A Warning, not an Error: the wiki is not wrong, only unfurnished, and the
    fix is a `touch`. Silent unless `protocols/` is present, which is what says
    this tree is a generated wiki rather than a directory with a CLAUDE.md in
    it.
    """
    if not (root / "protocols").is_dir():
        return
    for rel, why in sorted(BOOTSTRAP_PATHS.items()):
        if not (root / rel).exists():
            rep.warn(rel, "missing — %s. Bootstrap creates it: a file created "
                          "on first write is a file that stays absent until "
                          "something needs it, and then silently" % why)


def check_raw_names(root, rep):
    """The slug is an identifier, not a description.

    The cap is on the basename because that is what a `[[raw/...]]` citation
    carries, and the warning is meant to land before any page does cite it:
    afterwards the rename is a sweep of every link naming the file, which is
    the same shape of work as a retraction sweep and just as easy to leave
    half-done. Sidecars and text extracts inherit the artifact's name, so only
    the artifact is reported — fixing it fixes them.
    """
    for f in sorted((root / "raw").rglob("*")):
        if not f.is_file() or f.name.endswith(".prov.yml"):
            continue
        if (f.parent / f.stem).is_file():
            continue  # X.pdf.txt — a derived extract, named by its artifact
        if len(f.name) > RAW_NAME_CAP:
            rep.warn(f.relative_to(root),
                     "%d-character filename, over the %d cap — the slug is an "
                     "identifier, not a description; topics and the source's "
                     "own title belong in the sidecar. Rename it before a page "
                     "cites it" % (len(f.name), RAW_NAME_CAP))


def rationalization_msg(phrase):
    return ("\"%s\" — a scope reduction taken unilaterally. Complete the step, "
            "or ask the user for the reduction and wait for the answer; there "
            "is no third option" % phrase)


def check_rationalization(root, rep):
    """The log is where the tell actually lands — the model narrates the skip
    in the operation log rather than in a page. check_page covers `wiki/`, so
    the PreToolUse gate declines the write; this covers the append-only files
    no gate watches, plus `STATE.md`: a skip rationalized into the handoff is
    read as settled by every session after it."""
    for name in list(RATIONALIZATION_FILES) + log_periods(root):
        f = root / name
        if not f.is_file():
            continue
        for line_no, line in enumerate(read(f).splitlines(), 1):
            for phrase in dict.fromkeys(m.group(0).lower()
                                        for m in RATIONALIZATION_RE.finditer(line)):
                rep.error("%s:%d" % (name, line_no), rationalization_msg(phrase))


def check_log_rotation(root, rep):
    """The log rotates by period, not by threshold: entries append to
    `log/YYYY-MM.md`, whose path is a function of the date, and `log.md` holds
    one line per period. Nothing has to notice a ceiling — which is the point,
    because in the field nothing did, and a log specified as one line per
    operation reached 1.8 MB."""
    f = root / "log.md"
    if not f.is_file():
        return
    n = sum(1 for line in read(f).splitlines() if LOG_ENTRY_RE.match(line))
    if n:
        rep.warn("log.md", "%d operation entr%s in the period index — entries "
                           "append to `log/YYYY-MM.md`; `log.md` lists periods. "
                           "Move each one into the period it is dated for"
                 % (n, "y" if n == 1 else "ies"))


def same_commit(a, b):
    """Recorded hashes may be abbreviated. Compare on the shorter prefix, never
    on fewer than 7 characters — below that a match means nothing."""
    n = min(len(a), len(b))
    return n >= SHORT_HASH and a[:n].lower() == b[:n].lower()


def git_last_commit(root, rel):
    """Hash of the last commit touching `rel`. Empty when git cannot answer:
    no git on PATH, not a repository, or the path was never committed."""
    try:
        r = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%H",
                            "--", str(rel)],
                           capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return ""
    return r.stdout.strip() if r.returncode == 0 else ""


def git_added_at(root, path):
    """Commit time of the last commit that ADDED a file under `path`. Empty
    when git cannot answer or nothing under it was ever added."""
    try:
        r = subprocess.run(["git", "-C", str(root), "log", "-1",
                            "--diff-filter=A", "--format=%ct", "--", path],
                           capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return ""
    return r.stdout.strip() if r.returncode == 0 else ""


def check_growth_ratio(root, rep):
    """Accretion detector, and posture-independent like every check here.

    The four lowest-supervision sessions measured in the field — two human
    turns each, 128 to 213 tool calls — produced the identical shape every
    time: raw files in, edits appended to one already-oversized page, zero new
    pages and zero splits. Every structural repair in the corpus was
    owner-initiated. A wiki that only grows sideways looks busy and is not
    building, and `autonomous` was sold on a promise that lint would catch this.

    The window is git's rather than a state file's: raw/ gaining an artifact
    more recently than wiki/ gained a page means the wiki accreted since it
    last built. Silent on a wiki with no pages at all — a fresh bootstrap has
    seeds and no pages by construction, and a check that fires there gets
    waived, which costs more than the check is worth.
    """
    if not any((root / "wiki").rglob("*.md")):
        return
    raw_at, page_at = git_added_at(root, "raw"), git_added_at(root, "wiki")
    if raw_at and page_at and int(raw_at) > int(page_at):
        rep.error("wiki/", "raw/ gained an artifact after wiki/ last gained a "
                           "page — accreting, not building. If the next unit of "
                           "work is edits to pages that already exist, the "
                           "actual work is probably a split")


def vocab_rows(text):
    """Body rows of the table under `## Canonical vocabulary` in CLAUDE.md.

    None when that section is absent: a CLAUDE.md this script does not
    recognize is not this check's business. `[]` when the section is there and
    holds no table rows, which is a finding.
    """
    m = VOCAB_SECTION_RE.search(text)
    if m is None:
        return None
    rows, ruled = [], False
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and all(TABLE_RULE_RE.match(c) for c in cells):
            rows, ruled = [], True  # everything above the rule was the header
            continue
        rows.append(cells)
    return rows if ruled else []


def vocab_term(row):
    """What a page would be held against: the preferred spelling if the row
    names one (column 3 per the schema), else the term itself."""
    cells = [re.sub(r"[`*_]", "", c).strip() for c in row]
    preferred = cells[2] if len(cells) > 2 else ""
    return preferred if preferred not in ("", "-", "—") else cells[0]


def check_vocabulary(root, rep):
    """The vocabulary table is lint's terminology baseline, not a glossary.

    In the field it launched at one term and reached 48, and at that size
    nothing in it is load-bearing — the drift check it feeds becomes noise and
    the table becomes a place terms go to be collected. Two numbers hold it
    down: a row is earned at three pages, and twenty rows is the consolidation
    trigger.

    The earned-row half is computed only once the trigger has fired. Below it
    the rows cost nothing, and a young wiki whose every seeded term is still
    under three pages would get a wall of warnings for having just started. At
    the trigger the unearned rows are exactly the list consolidation needs.
    """
    claude = root / "CLAUDE.md"
    if not claude.is_file():
        return
    rows = vocab_rows(read(claude))
    if rows is None:
        return
    if not rows:
        rep.warn("CLAUDE.md", "vocabulary table has no rows — lint has no "
                              "terminology baseline to hold pages against")
        return
    if len(rows) >= VOCAB_ERROR_ROWS:
        rep.error("CLAUDE.md", "vocabulary table has %d rows, over the %d "
                               "ceiling — a table this long is a glossary, not "
                               "a lint baseline; consolidate below %d"
                  % (len(rows), VOCAB_ERROR_ROWS, VOCAB_TRIGGER_ROWS))
    elif len(rows) >= VOCAB_TRIGGER_ROWS:
        rep.warn("CLAUDE.md", "vocabulary table has %d rows — the "
                              "consolidation trigger; fold aliases into their "
                              "anchors before adding a row" % len(rows))
    else:
        return
    texts = [read(p) for p in sorted((root / "wiki").rglob("*.md"))]
    if not texts:
        return
    unearned = [t for t in (vocab_term(r) for r in rows) if t and sum(
        bool(re.search(r"(?<!\w)%s(?!\w)" % re.escape(t), x, re.I))
        for x in texts) < VOCAB_MIN_PAGES]
    if unearned:
        rep.warn("CLAUDE.md", "%d of %d rows name a term appearing on fewer "
                              "than %d pages — earn or drop them first: %s"
                 % (len(unearned), len(rows), VOCAB_MIN_PAGES,
                    ", ".join(unearned[:8]) + (" …" if len(unearned) > 8
                                               else "")))


def check_verifications(root, rep):
    """The audit records written by protocols/truth-audit.md.

    Exactly three things here are mechanical: the record names a page that
    exists, it carries the hash of the page state it read, and that hash is
    still the page's latest. The third is what makes the record expire.

    It also puts a floor under the independence rule. A record can only be
    current if it was committed *after* the commit it names — nothing can stamp
    the hash of a commit it is itself part of. So a verification written in the
    same turn as its page is stale from birth, which is what the field wiki's
    208 same-turn verification files would have been.

    The floor is not the rule. Whether the auditing context authored the page is
    `[norm — not enforced]`; two commits from one session look the same as two
    commits from two.
    """
    vdir = root / "notes" / "verify"
    if not vdir.is_dir():
        return
    # One probe, so a wiki that is not a repository costs one subprocess rather
    # than one per record. The shape checks below run either way.
    in_repo = bool(git_last_commit(root, "."))
    for vf in sorted(vdir.rglob("*.verify.md")):
        rel = vf.relative_to(root)
        fields = frontmatter(read(vf))
        target = (fields.get("verifies") or [""])[0].strip()
        stamped = (fields.get("verified-commit") or [""])[0].strip()
        if not target:
            rep.error(rel, "no `verifies:` — an audit record that does not name "
                           "the page it read verifies nothing")
            continue
        if not (root / target).is_file():
            rep.error(rel, "`verifies: %s` is not on disk" % target)
            continue
        if not stamped:
            rep.error(rel, "no `verified-commit:` — a record with no hash cannot "
                           "go stale, so it never expires")
            continue
        page_at = git_last_commit(root, target) if in_repo else ""
        if page_at and not same_commit(stamped, page_at):
            rep.warn(rel, "STALE-VERIFICATION: verified `%s` at `%s`, which is "
                          "now at `%s` — queue it for the next audit batch, and "
                          "not in the session that moved it"
                     % (target, stamped[:SHORT_HASH], page_at[:SHORT_HASH]))


def check_sidecar(root, artifact, rep, where):
    p = root / artifact
    side = p.with_suffix(p.suffix + ".prov.yml")
    if not side.is_file():
        rep.error(where, "cited artifact `%s` has no %s — a missing sidecar "
                         "is a forged artifact, not a paperwork lapse"
                  % (artifact, side.name))
        return
    fields = frontmatter("---\n" + read(side) + "\n---\n")
    declared_bytes = next(iter(fields.get("bytes", [])), None)
    declared_hash = next(iter(fields.get("sha256", [])), None)
    actual_bytes = p.stat().st_size
    if declared_bytes and declared_bytes.isdigit() and \
            int(declared_bytes) != actual_bytes:
        rep.error(where, "`%s` is %d bytes, sidecar declares %s — the file "
                         "changed since custody was recorded"
                  % (artifact, actual_bytes, declared_bytes))
    if declared_hash and not declared_hash.endswith("…"):
        actual = hashlib.sha256(p.read_bytes()).hexdigest()
        if actual != declared_hash:
            rep.error(where, "`%s` sha256 mismatch — sidecar says %s, file "
                             "hashes to %s" % (artifact, declared_hash[:12],
                                               actual[:12]))


def check_retraction(rel, text, rep):
    """The `## Retracted` ledger, per CLAUDE.md's Retraction section.

    Three shape rules, all cheap: a strike carries a ledger entry, a ledger
    entry names the artifact that falsified the claim, and it records the
    downstream sweep — including a sweep that found nothing, since an
    unrecorded sweep is indistinguishable from one that never ran.

    What no regex can check is whether the phrase swept for was the right
    phrase. That is `[norm — not enforced]`, and it is the reason this whole
    convention is a workaround: the durable form is a computation over the
    support graph, not a rule in a file.
    """
    struck = STRIKE_RE.search(text)
    has_ledger = RETRACTED_HEAD_RE.search(text)
    if struck and not has_ledger:
        rep.error(rel, "struck-through text with no `## Retracted` ledger — a "
                       "retraction nobody can date, source, or audit")
    if not has_ledger:
        return
    body = text[has_ledger.end():]
    entries = 0
    for line in body.splitlines():
        line = line.strip()
        if line.startswith("## "):
            break
        if not line.startswith("- "):
            continue
        entries += 1
        if not STRIKE_RE.search(line):
            rep.error(rel, "`## Retracted` entry does not strike the claim it "
                           "retracts: %s" % line[:60])
        if "[[raw/" not in line:
            rep.error(rel, "`## Retracted` entry names no disconfirming "
                           "artifact: %s" % line[:60])
        if not SWEEP_RE.search(line):
            rep.error(rel, "`## Retracted` entry records no downstream sweep — "
                           "log the count even when it is zero: %s" % line[:60])
    if not entries:
        rep.error(rel, "`## Retracted` section with no entries — remove the "
                       "heading or file the retraction under it")


def check_page(root, page, rep, text=None):
    """`text` overrides what is on disk, so the PreToolUse gate can check a
    page before it is written rather than after."""
    rel = page.relative_to(root)
    if text is None:
        text = read(page)
    check_retraction(rel, text, rep)
    fields = frontmatter(text)

    for entry in fields.get("sources", []):
        path = cited_path(entry)
        if not path:
            continue
        target = root / path
        if path.startswith("notes/"):
            rep.error(rel, "sources: names `%s` — a note is never a source"
                      % path)
        elif not target.exists():
            rep.error(rel, "sources: names `%s`, which is not on disk" % path)
        elif target.stat().st_size == 0:
            rep.error(rel, "sources: names `%s`, which is empty" % path)
        elif target.suffix.lower() == ".md":
            rep.error(rel, "sources: names `%s` — a .md under raw/ is not an "
                           "artifact" % path)
        else:
            check_sidecar(root, path, rep, rel)

    for m in MARKER_RE.finditer(text):
        rep.error(rel, "%s marker in a shipped page — the page is what lies "
                       "in the interval" % m.group(0))

    if NEGATION_RE.search(text) and "## Search declared" not in text:
        rep.error(rel, "negative or closing claim with no `## Search "
                       "declared` block naming what was not searched")

    # Matched against whitespace-normalized text: prose wraps, and a tripwire
    # that a line break walks through is not a tripwire.
    for phrase in dict.fromkeys(m.group(0).lower() for m in
                                RATIONALIZATION_RE.finditer(normalize(text))):
        rep.error(rel, rationalization_msg(phrase))

    for line_no, line in enumerate(text.splitlines(), 1):
        links = RAWLINK_RE.findall(line)
        for link in ANYLINK_RE.findall(line):
            if not (root / link).exists():
                basename = Path(link).name
                found = [p for p in root.rglob(basename) if p.is_file()] or \
                        [p for p in root.rglob(basename + ".*")
                         if p.is_file() and p.suffix != ".yml"]
                hint = " (a file with that basename exists at `%s` — full "\
                       "path or fail)" % found[0].relative_to(root) \
                       if found else ""
                rep.error("%s:%d" % (rel, line_no),
                          "`[[%s]]` does not resolve%s" % (link, hint))
        if not links:
            continue
        quotes = [q or c for q, c in QUOTE_RE.findall(line)]
        for artifact in links:
            layer = text_layer(root, artifact)
            if layer is None:
                if quotes:
                    rep.note("%s:%d" % (rel, line_no),
                             "no text layer for `%s` — quotes here cannot be "
                             "checked; add the extract" % artifact)
                continue
            haystack = normalize(read(layer))
            for q in quotes:
                if normalize(q) not in haystack:
                    rep.error("%s:%d" % (rel, line_no),
                              "quote attributed to `%s` is not in it: \"%s…\""
                              % (artifact, q[:60]))
            n_lines = len(read(layer).splitlines())
            for start, end in LOCUS_RE.findall(line):
                for num in (start, end):
                    if num and int(num) > n_lines:
                        rep.error("%s:%d" % (rel, line_no),
                                  "locus line %s exceeds `%s` (%d lines)"
                                  % (num, layer.relative_to(root), n_lines))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".", help="wiki root (default: cwd)")
    ap.add_argument("--quiet", action="store_true",
                    help="print only the summary line")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    rep = Report()
    check_sizes(root, rep)
    check_rationalization(root, rep)
    check_log_rotation(root, rep)
    check_growth_ratio(root, rep)
    check_bootstrap(root, rep)
    check_inheritance(root, rep)
    check_vocabulary(root, rep)
    check_verifications(root, rep)
    if (root / "raw").is_dir():
        check_ungrounded_raw(root, rep)
        check_raw_names(root, rep)
        check_image_runs(root, rep)
    for page in sorted((root / "wiki").rglob("*.md")):
        check_page(root, page, rep)

    text = rep.render()
    print(text.splitlines()[-1] if args.quiet else text)
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
