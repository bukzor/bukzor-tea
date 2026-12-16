"""What the carry imports of this workspace: the record, and nothing that boxes or drives a run.

[!DRAFT] agent-authored 2026-12-15, unit 025 of the trust plan, vetoable.
"""

import ast
from pathlib import Path

SOURCE = Path(__file__).parents[1] / "src" / "carry"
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


def test_the_carry_imports_the_record_and_no_other_package_of_ours():
    reached = set[str]().union(*(imported(p) for p in SOURCE.glob("*.py")))
    assert reached & WORKSPACE - {"carry"} == {"record"}
