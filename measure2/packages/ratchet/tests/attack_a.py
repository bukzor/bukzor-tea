"""Shared by attacker A's tests (`test_attack_a_*.py`): what the derived reports say of a tree.

"The derived state shows it" is read as generously as the reports allow: a
change shows if a report that flags (`lint`, `checks`,
`edits-after-acceptance`) prints a line naming the changed path or a directory
above it, or if `status` gives a node that held the path a different state
than it had before. Absence is not showing: a node `status` no longer lists
shows nothing.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence

import pytest
from ratchet import cli

FLAGGING = ("lint", "checks", "edits-after-acceptance")

type Lines = list[dict[str, object]]


def report(capsys: pytest.CaptureFixture[str], command: str) -> tuple[int, Lines]:
    """`ratchet --root questions COMMAND`: its exit status and its JSON lines."""
    _ = capsys.readouterr()
    code = cli.main(["--root", "questions", command])
    return code, [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def status(capsys: pytest.CaptureFixture[str]) -> Mapping[str, object]:
    """Each node's path -> state."""
    return {str(line["path"]): line["state"] for line in report(capsys, "status")[1]}


def flags(command: str, line: Mapping[str, object]) -> bool:
    """Whether a report's line flags something: `checks` lists every check, and flags only
    one that disagrees with a holding or failing answer; the others print only flags."""
    if command == "checks":
        return line.get("state") in ("holds", "fails") and line.get("exit") != 0
    return True


def flagged(capsys: pytest.CaptureFixture[str]) -> Sequence[str]:
    """Every line the flagging reports print that flags something, as `COMMAND: JSON`."""
    return [
        f"{command}: {json.dumps(line)}"
        for command in FLAGGING
        for line in report(capsys, command)[1]
        if flags(command, line)
    ]


def shown(
    path: str, flags: Sequence[str], before: Mapping[str, object], after: Mapping[str, object]
) -> bool:
    """Whether a change at `path` (from the work tree, `questions/...`) shows, as the module says."""
    parts = path.split("/")
    above = ["/".join(parts[:n]) for n in range(2, len(parts) + 1)]
    named = any(f'"{p}"' in flag for p in above for flag in flags)
    named |= any(f'"{path}/' in flag for flag in flags)
    restated = any(p in before and p in after and before[p] != after[p] for p in above)
    return named or restated
