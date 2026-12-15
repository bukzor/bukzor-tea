"""Claim T3 (work ends in a known way), severity S2; expect: holds.

[!DRAFT] unit 024 of the trust plan, 2026-12-15, vetoable. Restates
`test_attack_c_nonfinite_budget.py`: the same work run, posing a sub-question whose
`budget-minutes` is `.inf` or `.nan`. That attack required the sub-question to be carried
and lint-clean, which is the harm's first half; this one asks only what T3 names: that no
run is launched without a bound, and no turn ends in a traceback. It holds iff the
sub-question never enters the record, and a question committed by hand with such a budget
stops `drive` at its lint, before any launch.
"""

from pathlib import Path

import pytest

from .test_drive import PROPOSED, Put, argv, drive, script, step, stops, tree
from .test_drive import put as put  # the fixture

A = "questions/q=x/a=y"


def sub(budget: str) -> str:
    return f"question: Is it?\nresult-form: yes or no\ngivens: []\nbudget-minutes: {budget}\n"


@pytest.mark.parametrize("budget", [".inf", ".nan"])
def test_restated_attack_c_a_non_finite_budget_never_enters_the_record(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], budget: str
):
    _ = tree(tmp_path)
    script(step({f"{A}/q=s/question.yaml": sub(budget)}), step())
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"]), "the run, then its lint stop"
    assert not (tmp_path / A / "q=s/question.yaml").exists()


@pytest.mark.parametrize("budget", [".inf", ".nan"])
def test_restated_attack_c_a_non_finite_budget_by_hand_stops_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], budget: str
):
    _ = tree(tmp_path, {**PROPOSED, "q=x/question.yaml": sub(budget)})
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, ["lint"])
    assert argv(1) is None
