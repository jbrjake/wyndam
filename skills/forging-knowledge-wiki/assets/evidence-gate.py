#!/usr/bin/env python3
"""PreToolUse gate — runs the evidence checks on a wiki page BEFORE it lands.

Copied verbatim into <wiki>/scripts/evidence-gate.py at generation, beside
evidence-lint.py, whose checks it reuses (one implementation, so the gate and
the lint can never drift apart). Register it in <wiki>/.claude/settings.json:

    {"hooks": {"PreToolUse": [{"matcher": "Write|Edit",
      "hooks": [{"type": "command",
                 "command": "python3 scripts/evidence-gate.py"}]}]}}

Reads the hook payload on stdin. Exit 0 lets the write through; exit 2 blocks
it and returns the findings to the model as the reason. Anything that is not a
write to a wiki/ page passes straight through.

This is the half of enforcement the model cannot route around by choosing not
to run lint. Lint after the fact tells you a page is forged; this declines to
write it.
"""

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "evidence_lint", HERE / "evidence-lint.py")
EL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EL)


def candidate_text(tool, tool_input, target):
    """What the file will contain if this call is allowed."""
    if tool == "Write":
        return tool_input.get("content", "")
    old = tool_input.get("old_string", "")
    new = tool_input.get("new_string", "")
    current = target.read_text(encoding="utf-8", errors="replace") \
        if target.is_file() else ""
    if not old:
        return current
    count = -1 if tool_input.get("replace_all") else 1
    return current.replace(old, new, count)


def main():
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0

    tool = payload.get("tool_name", "")
    tool_input = payload.get("tool_input", {})
    raw_path = tool_input.get("file_path")
    if tool not in ("Write", "Edit") or not raw_path:
        return 0

    target = Path(raw_path).resolve()
    root = Path(payload.get("cwd") or Path.cwd()).resolve()
    try:
        rel = target.relative_to(root)
    except ValueError:
        return 0
    if rel.parts[:1] != ("wiki",) or target.suffix != ".md":
        return 0

    rep = EL.Report()
    EL.check_page(root, target, rep,
                  text=candidate_text(tool, tool_input, target))
    if not rep.errors:
        return 0

    print("Evidence contract — this write is blocked (protocols/evidence.md):",
          file=sys.stderr)
    for where, msg in rep.errors:
        print("  - %s: %s" % (where, msg), file=sys.stderr)
    print("\nFix the evidence, not the wording. If a source cannot be "
          "obtained, record BLOCKED and do not write the page.",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
