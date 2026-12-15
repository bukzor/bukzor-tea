"""T3: a question's `budget-minutes` may be `.inf` or `.nan`. The schema admits both
(`exclusiveMinimum: 0` passes infinity and NaN), lint passes, and a work run may pose such a
sub-question. `drive.launched` then derives its kill deadline from it, and `run_until`'s
`communicate(timeout=...)` raises just after the box is started: the run has no bound, the
turn ends in a traceback, and nothing of the run is recorded."""

from pathlib import Path

import pytest
from .test_drive import Put, argv, cli_lines, drive, git, script, step, tree
from .test_drive import put as put  # the fixture

A = "questions/q=x/a=y"


@pytest.mark.parametrize("budget", [".inf", ".nan"])
def test_a_posed_sub_question_with_a_non_finite_budget_unbounds_its_runs(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], budget: str
):
    _ = tree(tmp_path)
    sub = f"question: Is it?\nresult-form: yes or no\ngivens: []\nbudget-minutes: {budget}\n"
    script(step({f"{A}/q=s/question.yaml": sub}), step())
    assert drive(capsys)[0] == 0, "the work run's sub-question is carried"
    assert cli_lines(capsys, "lint") == (0, []), "and the record it makes is lint-clean"
    try:
        outcome = repr(drive(capsys))
    except Exception as error:  # noqa: BLE001
        outcome = f"raised {error!r}"
    status = git(tmp_path, "status", "--porcelain", "--", "questions")
    assert not outcome.startswith("raised"), (
        f"the propose run on q=s was handed to the box ({argv(2, "boxed") is not None}) and drive {outcome}; "
        f"uncommitted: {status!r}"
    )
