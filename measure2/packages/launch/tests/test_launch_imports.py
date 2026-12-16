"""What the launch imports of this workspace: the box and the record, and never the driver, so
that a unit is launched without the schedule. (The brief named the carry too; the launch commits
a unit's directory by its own two git commands, since the carry's commit forces ignored files.)

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.
"""

import ast
from pathlib import Path

SOURCE = Path(__file__).parents[1] / "src" / "launch"
WORKSPACE = frozenset({"box", "record", "carry", "drive", "launch", "ratchet", "tripwires"})


def imported(path: Path) -> frozenset[str]:
    """The top-level packages that the module at `path` imports by name, by any form of import."""
    found: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            found.add(node.module.split(".")[0])
        elif isinstance(node, ast.Import):
            found.update(a.name.split(".")[0] for a in node.names)
    return frozenset(found)


def test_the_launch_imports_the_box_and_the_record_but_not_the_driver():
    reached = set[str]().union(*(imported(p) for p in SOURCE.glob("*.py")))
    assert reached & WORKSPACE - {"launch"} == {"box", "record"}
