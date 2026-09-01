#!/usr/bin/env python3
"""Support tool for tests/test-evidence-lint.sh. Standard library only.

    fixture-tool.py seal <src> <dest>
    fixture-tool.py payload <tool> <root> <page> <content-file>
    fixture-tool.py payload-edit <root> <page> <old-string> <new-string>

`seal` copies the committed fixture wiki into a scratch root and fills in the
values that must not be hardcoded. Sidecars ship with `bytes: AUTO` and
`sha256: AUTO`; seal replaces them with the artifact's real size and digest.
That is the whole reason this tool exists: a sidecar with a hardcoded correct
hash rots the first time a fixture byte changes, and a rotted fixture reports
a failure that has nothing to do with the code under test.

The deliberately-wrong sidecars are the mirror image — `bytes: 999999` and a
sha256 of 64 zeros are hardcoded on purpose, because a wrong value stays wrong
no matter what the artifact does. Only correctness is fragile, so only
correctness is generated.

seal also writes the size-ceiling fixtures. They are derived, not authored:
committing a 100 KB file to assert a 100 KB ceiling is 100 KB of repo for one
integer.

`payload` emits a PreToolUse hook payload on stdout so the gate can be driven
the way Claude Code actually drives it.
"""

import hashlib
import json
import shutil
import sys
from pathlib import Path

# Kept in step with evidence-lint.py's PAGE_/ROOT_ constants. The test asserts
# the linter's own numbers appear in its output, so a drift here surfaces there
# rather than silently weakening the check.
PAGE_WARN_LINES, PAGE_ERROR_LINES = 400, 600
ROOT_WARN_BYTES, ROOT_ERROR_BYTES = 50_000, 100_000
STATE_ERROR_LINES = 150
RAW_NAME_CAP = 80

FILLER = "Filler line %d, present only to give the size check something to count.\n"


def seal(src: Path, dest: Path) -> None:
    shutil.copytree(src, dest, dirs_exist_ok=True)

    for side in sorted((dest / "raw").rglob("*.prov.yml")):
        artifact = Path(str(side)[: -len(".prov.yml")])
        if not artifact.is_file():
            sys.exit("seal: sidecar %s has no artifact beside it" % side.name)
        text = side.read_text(encoding="utf-8")
        text = text.replace("bytes: AUTO", "bytes: %d" % artifact.stat().st_size)
        text = text.replace(
            "sha256: AUTO",
            "sha256: %s" % hashlib.sha256(artifact.read_bytes()).hexdigest())
        # Guard on value lines only — the tamper sidecars name AUTO in their
        # comments to explain why they do not use it.
        left = [ln for ln in text.splitlines()
                if not ln.lstrip().startswith("#") and ln.endswith("AUTO")]
        if left:
            sys.exit("seal: unreplaced AUTO in %s: %s" % (side.name, left))
        side.write_text(text, encoding="utf-8")

    # Size ceilings. Line counts land one over each threshold so an off-by-one
    # in the comparison flips the severity and the test notices.
    (dest / "wiki" / "oversize.md").write_text(
        "".join(FILLER % i for i in range(1, PAGE_ERROR_LINES + 2)),
        encoding="utf-8")
    (dest / "wiki" / "warnsize.md").write_text(
        "".join(FILLER % i for i in range(1, PAGE_WARN_LINES + 2)),
        encoding="utf-8")

    # log/2026-07.md proves the ceiling followed the entries through the
    # rotation: a period file is bounded exactly like the root file it replaced.
    for name, target in (("index.md", ROOT_ERROR_BYTES),
                         ("log.md", ROOT_WARN_BYTES),
                         ("log/2026-07.md", ROOT_ERROR_BYTES)):
        body = []
        size = 0
        i = 0
        while size <= target:
            i += 1
            line = FILLER % i
            body.append(line)
            size += len(line.encode("utf-8"))
        (dest / name).write_text("".join(body), encoding="utf-8")

    # An artifact one character over the filename cap. Derived like the size
    # fixtures, and for the same reason — a name whose length is typed by hand
    # stops testing the boundary the moment the constant moves. It is cited by
    # nothing, which is the state the warning is written for.
    over = "2026-06-11_" + "a" * (RAW_NAME_CAP + 1 - len("2026-06-11_.txt"))
    (dest / "raw" / (over + ".txt")).write_text(
        "Bytes from outside the model, under a name nobody can read.\n",
        encoding="utf-8")

    # log.md carries the anti-rationalization tell as well as its size warning.
    # This is where the tell actually lands in the field: the model narrates the
    # skip in the operation log, which no PreToolUse gate watches.
    with (dest / "log.md").open("a", encoding="utf-8") as fh:
        fh.write("## [2026-06-11 14:02] grow | pathway page | audit already "
                 "closed upstream, so the quote check can be skipped here.\n")

    # STATE.md trips both of its own checks at once: one line over the ceiling,
    # with the tell on the last line. The handoff is the worst place for a
    # rationalization to sit, because every later session reads it as settled.
    state = ["# STATE\n"]
    state += [FILLER % i for i in range(1, STATE_ERROR_LINES)]
    state.append("Next action: no need to re-verify the pre-infusion quotes.\n")
    (dest / "STATE.md").write_text("".join(state), encoding="utf-8")


def emit(tool: str, root: Path, page: Path, tool_input: dict) -> None:
    tool_input["file_path"] = str(page)
    json.dump({"tool_name": tool, "cwd": str(root), "tool_input": tool_input},
              sys.stdout)


def payload(tool: str, root: Path, page: Path, content_file: Path) -> None:
    emit(tool, root, page,
         {"content": content_file.read_text(encoding="utf-8")})


def payload_edit(root: Path, page: Path, old: str, new: str) -> None:
    """The Edit branch needs an `old_string` that is really in the target: the
    gate reconstructs the post-edit text with str.replace, so an anchor that
    does not match yields the file unchanged and the gate correctly passes it.
    A test that gets this wrong asserts nothing while looking green."""
    emit("Edit", root, page, {"old_string": old, "new_string": new})


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "seal" and len(sys.argv) == 4:
        seal(Path(sys.argv[2]), Path(sys.argv[3]))
    elif cmd == "payload" and len(sys.argv) == 6:
        payload(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]),
                Path(sys.argv[5]))
    elif cmd == "payload-edit" and len(sys.argv) == 6:
        payload_edit(Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4],
                     sys.argv[5])
    else:
        sys.exit(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
