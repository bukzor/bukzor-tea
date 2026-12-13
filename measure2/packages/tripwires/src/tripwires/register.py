"""A register of things built too simply, each with the test that says it is outgrown.

A row's `outgrown-when` is a shell command. It exits zero while the simple
version still serves, and nonzero once it does not.
"""

from __future__ import annotations

import subprocess
from collections.abc import Mapping, Sequence
from pathlib import Path

import yaml

FIELDS = frozenset({"simplification", "underserves", "outgrown-when", "upgrade"})


def load_register(path: Path) -> Sequence[Mapping[str, str]]:
    rows = yaml.safe_load(path.read_text())
    assert isinstance(rows, list), path
    for row in rows:
        assert set(row) == FIELDS, (path, sorted(set(row) ^ FIELDS))
    return rows


def run_row(row: Mapping[str, str], cwd: Path) -> Mapping[str, object]:
    done = subprocess.run(
        row["outgrown-when"], shell=True, cwd=cwd, capture_output=True, text=True, check=False
    )
    output = (done.stdout + done.stderr).strip()[-400:]
    return {**row, "fired": done.returncode != 0, "output": output}
