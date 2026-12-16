"""What the driver imports of this workspace: the record, the carry, the box and the launch.

[!DRAFT] agent-authored 2026-12-15, unit 025 of the trust plan, vetoable.
"""

import ast
from pathlib import Path

SOURCE = Path(__file__).parents[1] / "src" / "drive"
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


def test_the_driver_imports_the_record_the_carry_the_box_and_the_launch():
    reached = set[str]().union(*(imported(p) for p in SOURCE.glob("*.py")))
    assert reached & WORKSPACE - {"drive"} == {"record", "carry", "box", "launch"}
