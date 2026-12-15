"""What a run may add to the record, and the judging of a run's copy against it.

A run is launched on one directory of the tree for one action, and works on a
copy of its view (`view`). Only an addition is ever carried, and only one its
action's write set allows (`WRITE_SETS`); everything else is dropped, with the
reason. Judging is bounded before anything is read, and changes nothing.
"""

from __future__ import annotations

from collections.abc import Collection, Mapping, Sequence
from pathlib import Path
from typing import Literal

from record import git, lint, tree
from record.derive import Action
from record.tree import File, Files

from .view import is_run_record

# WRITE_SETS: what a run may add inside its own directory, by the action it was
# launched for, and by the part of its ending each addition belongs to. A pattern
# is a path from the run's directory: `a=*` or `q=*` matches a directory no commit
# holds yet, and `OTHER` a file outside any `q=` or `a=` directory whose name is
# not a record's (the code a check runs). Whatever matches none is not carried.
# No action adds a name beginning with `.`, a run record, `need.yaml`, or
# instructions that a later run started at or below them would load
# (`NEVER_ADDED`). A work run's ending is one of `ENDINGS`, each marked by the
# file named there; one that leaves both has neither carried. Each action's role
# definition names its endings, and a test holds the two to agree.
type Part = Literal["answers", "finding", "sub-questions", "verdict", "notes"]
OTHER = "**"
FINDING = ("finding.yaml", "result.json", "check", OTHER)
WRITE_SETS: Mapping[Action, Mapping[Part, Sequence[str]]] = {
    "propose": {"answers": ("a=*/answer.yaml", "a=*/notes.yaml"), "notes": ("notes.yaml",)},
    "work": {
        "finding": FINDING,
        "sub-questions": ("q=*/question.yaml",),
        "notes": ("notes.yaml",),
    },
    "decompose": {"sub-questions": ("q=*/question.yaml",), "notes": ("notes.yaml",)},
    "compose": {"finding": FINDING, "notes": ("notes.yaml",)},
    "accept": {"verdict": ("verdict.yaml",), "notes": ("notes.yaml",)},
}
ENDINGS: Mapping[Part, str] = {"finding": "finding.yaml", "sub-questions": "q=*/question.yaml"}
NEVER_ADDED = frozenset({"need.yaml", "CLAUDE.md", "CLAUDE.local.md"})
type Reason = Literal[
    "changed",
    "removed",
    "ignored",
    "not-addable",
    "two-endings",
    "run-failed",
    "lint",
    "check",
    "refused",
    "too-large",
]
# What a run may add, in files and in bytes, before anything of it is read: past either, all of
# it is dropped unread (`too-large`), so judging it is bounded.
MAX_ADDED_FILES = 500
MAX_ADDED_BYTES = 4 * 2**20


def matches(pattern: str, parts: Sequence[str], directory: str, committed: Collection[str]) -> bool:
    """Whether `parts`, a path from the run's `directory`, matches a pattern of `WRITE_SETS`.

    `committed` holds every directory (from the tree's root) that the record has.
    """
    if pattern == OTHER:
        names = lint.RECORDS["q"] | lint.RECORDS["a"]
        nested = any(tree.kind_of(part) for part in parts)
        return not nested and (len(parts) > 1 or parts[0] not in names)
    pieces = pattern.split("/")
    if len(pieces) != len(parts):
        return False
    for n, (piece, part) in enumerate(zip(pieces, parts)):
        if piece.endswith("=*"):
            if not part.startswith(piece[:-1]):
                return False
            if "/".join([directory, *parts[: n + 1]]) in committed:
                return False
        elif piece != part:
            return False
    return True


def git_path(name: str) -> bool:
    """Whether `name`, as `tree.read_files` gives it, is a path git and the record can hold: one
    that is UTF-8."""
    try:
        _ = name.encode()
    except UnicodeEncodeError:
        return False
    return True


def part_of(
    action: Action, directory: str, name: str, file: File, committed: Collection[str]
) -> Part | None:
    """The part of the run's ending that the added file `name` belongs to, if any may hold it."""
    if not name.startswith(directory + "/") or file.mode not in ("100644", "100755"):
        return None
    if not git_path(name):
        return None
    parts = name.removeprefix(directory + "/").split("/")
    if any(p.startswith(".") for p in parts) or parts[-1] in NEVER_ADDED:
        return None
    if is_run_record(name):
        return None
    for part, patterns in WRITE_SETS[action].items():
        if any(matches(pattern, parts, directory, committed) for pattern in patterns):
            return part
    return None


def judge(
    action: Action,
    directory: str,
    record: Files,
    after: Files,
    ignored: Collection[str],
) -> tuple[dict[str, File], list[tuple[str, Reason]]]:
    """What of a run's copy is carried, and each path dropped with the reason.

    `record` is what the copy held at launch and `after` what it holds now, by
    path from the tree's root; the run was launched for `action` on
    `directory`. Only an addition is ever carried: the file of a part of the
    action's write set (`WRITE_SETS`), not matched by an ignore rule
    (`ignored`), and of the run's one ending.
    """
    dropped: list[tuple[str, Reason]] = []
    for name, file in sorted(record.items()):
        if name not in after:
            dropped.append((name, "removed"))
        elif after[name] != file:
            dropped.append((name, "changed"))
    committed = {"/".join(n.split("/")[:i]) for n in record for i in range(1, n.count("/") + 1)}
    parts: dict[Part, dict[str, File]] = {}
    for name, file in sorted(after.items()):
        if name in record:
            continue
        # a path beneath a committed file would replace that file
        replaces = any(
            "/".join(name.split("/")[:i]) in record for i in range(1, name.count("/") + 1)
        )
        part = None
        if name not in ignored and not replaces:
            part = part_of(action, directory, name, file, committed)
        if part is None:
            dropped.append((name, "ignored" if name in ignored else "not-addable"))
        else:
            parts.setdefault(part, {})[name] = file

    def marked(part: Part) -> bool:
        mark = ENDINGS[part]
        found = (n.removeprefix(directory + "/").split("/") for n in parts.get(part, {}))
        return any(matches(mark, p, directory, committed) for p in found)

    ended = [part for part in ENDINGS if marked(part)]
    carried: dict[str, File] = {}
    for part, files in parts.items():
        reason: Reason | None = None
        if part in ENDINGS and part not in ended:
            reason = "not-addable"
        elif part in ENDINGS and len(ended) > 1:
            reason = "two-endings"
        if reason is None:
            carried |= files
        else:
            dropped.extend((name, reason) for name in files)
    return carried, dropped


def judge_copy(
    action: Action, root: Path, directory: str, before: Files, copy: Path
) -> tuple[dict[str, File], list[tuple[str, Reason]]]:
    """What of `copy`, a run's copy of its view, is carried, and each path dropped with the reason.

    `before` is what the copy held at launch, by path from the tree's root, and `root` the tree,
    whose ignore rules apply; the run was launched for `action` on `directory`. Past
    `MAX_ADDED_FILES` or `MAX_ADDED_BYTES` of additions, none of them is read (`too-large`).
    Reads `copy` and the ignore rules; changes nothing.
    """
    listed = tree.list_files(copy)
    added = [n for n in listed if n not in before]
    over = len(added) > MAX_ADDED_FILES or sum(listed[n] for n in added) > MAX_ADDED_BYTES
    after = {n: tree.read_file(copy / n) for n in listed if n in before or not over}
    ignored = git.ignored(root, [n for n in after if n not in before and git_path(n)])
    carried, dropped = judge(action, directory, before, after, ignored)
    dropped.extend((n, "too-large") for n in added if over)
    return carried, dropped
