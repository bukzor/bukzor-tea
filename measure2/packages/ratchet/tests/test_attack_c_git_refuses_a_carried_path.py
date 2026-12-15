"""T4: every party that spends is counted.

A work run leaves, beside its finding, a code file under a directory named `git~1`. `judge`
carries it (it is code beside a finding), and `git add` refuses the path (core.protectNTFS,
on by default). `drive.commit` adds the carried paths and the run's record in one command, so
the record is never committed: `spend`, which reads only `HEAD`, never counts the run, and the
next turn launches the same action again with the whole limit still "remaining".
"""

from pathlib import Path

import pytest

from .test_drive import LIMIT, PROPOSED, Put, cli_lines, drive, script, step, tree
from .test_drive import put as put  # the fixture

A = "questions/q=x/a=y"
FINDING = {
    f"{A}/finding.yaml": {"finding": "supported", "summary": "The count says so."},
    f"{A}/result.json": {"count": 1},
    f"{A}/check": "#!/bin/sh\nexit 0\n",
}


def test_a_run_whose_carry_git_refuses_is_still_counted(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "spend-limit.yaml": [{**LIMIT, "dollars": 1.0}]})
    script(step({**FINDING, f"{A}/lib/git~1/count.py": "print(1)\n"}))  # billed 0.25
    _ = drive(capsys)
    _, spend = cli_lines(capsys, "spend")
    assert spend[0]["dollars"] == 0.25, "the run's 0.25 dollars are not on the record"
