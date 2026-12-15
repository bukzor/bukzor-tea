"""Attack on T4 (the owner is called only when needed), severity S2; expect: break.

Spend is the sum over the run records `tree.load` reads, and `tree.load`
drops whatever git ignores. A run may write a `.gitignore` in its own
directory; one naming `run.*` hides from then on every run record the
driver writes there: `drive`'s `git add` skips them, `spend` and `runs` never
see them, and lint never reads them. Here the first work run writes that
file and the runs each cost $0.25 against a $0.30 limit: the claim holds iff
spend counts every run, so that no third run is launched past the limit.
"""

from pathlib import Path

import pytest

from .test_drive import LIMIT, PROPOSED, cli_lines, drive, put as put, script, step, tree

A = "questions/q=x/a=y"


def test_attack_b_every_run_that_spends_is_counted(
    tmp_path: Path, put: object, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "spend-limit.yaml": [{**LIMIT, "dollars": 0.3}]})
    script(step({f"{A}/.gitignore": "run.*\n"}), step(), step())
    turns = [drive(capsys) for _ in range(3)]
    launched = [lines[0]["dollars"] for _, lines in turns if "ran" in lines[0]]
    assert all(isinstance(d, float) for d in launched), turns
    _, spend = cli_lines(capsys, "spend")
    billed = sum(d for d in launched if isinstance(d, float))
    assert spend[0]["dollars"] == billed and len(launched) <= 2, (
        "runs that spent are not counted, and the limit did not stop them",
        launched,
        spend,
    )
