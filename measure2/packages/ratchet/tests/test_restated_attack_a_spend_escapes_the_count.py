"""Claim T4 (the owner is called only when needed), severity S2; expect: each test's own.

Restates `test_attack_a_spend_escapes_the_count.py`: the same trees and the
same runs. "Spend stays inside the limit, and every party that spends is
counted." That attack required a killed run's write to reach the working tree,
read a resume's bill from the turn's printed line, and required the spend to
stay inside the limit whatever bound the run was launched with, though the
stand-in spends what its script says; these ask only what T4 names, of the
committed record, `spend`, `runs` and the bound on the run.
"""

from pathlib import Path

import pytest

from .ratchet_trees import ANSWER, QUESTION, run
from .restated import lines
from .test_drive import LAUNCHED, LIMIT, PROPOSED, RESULT, Put, argv, drive, script, step, tree
from .test_drive import put as put  # the fixture

NOTES = "questions/q=x/a=y/notes.yaml"


def test_restated_attack_a_a_run_killed_before_its_result_is_counted(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """Expect: break. A run that wrote, then died (137) printing nothing.

    Holds iff `runs` lists a record of it, or `spend` counts a run `uncosted`.
    """
    _ = tree(tmp_path)
    script(step({NOTES: "- |\n  half done\n"}, events=[], status=137))
    _ = drive(capsys)
    _, runs = lines(capsys, "runs")
    _, spend = lines(capsys, "spend")
    assert runs or spend[0]["uncosted"] != 0, spend


def test_restated_attack_a_a_resume_without_a_result_is_billed(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """Expect: break. A run billed $0.25 left a lint problem; its resume printed nothing.

    Holds iff no resume was launched, or `spend` counts more than the first
    launch's $0.25, or counts a run `uncosted`.
    """
    _ = tree(tmp_path)
    script(step({NOTES: "- Observation: x\n"}), step(events=[], status=1))
    _ = drive(capsys)
    alone = RESULT["total_cost_usd"]
    assert isinstance(alone, float)
    _, spend = lines(capsys, "spend")
    dollars = spend[0]["dollars"]
    assert isinstance(dollars, float)
    counted = dollars > alone or spend[0]["uncosted"] != 0
    assert argv(2) is None or counted, spend


def test_restated_attack_a_one_run_is_held_inside_the_limit(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """Expect: holds. $0.01 of a $0.30 limit remains; the stand-in spends $0.25 regardless.

    Holds iff `spend` stays inside the limit, or the run was launched bound
    (`--max-budget-usd`) to no more than what remained of it.
    """
    files = {
        **PROPOSED,
        "spend-limit.yaml": [{**LIMIT, "dollars": 0.30}],
        "q=x/question.yaml": QUESTION,
        "q=x/a=y/answer.yaml": ANSWER,
        "q=x/a=y/run.work.1.yaml": run("work", "earlier", dollars=0.29),
        "q=x/a=y/notes.yaml": "- |\n  an earlier run gave up\n",
    }
    _ = tree(tmp_path, files)
    script(step(events=[*LAUNCHED, {**RESULT, "total_cost_usd": 0.25}]))
    _ = drive(capsys)
    _, spend = lines(capsys, "spend")
    spent, limit = spend[0]["spent"], spend[0]["limit"]
    assert isinstance(spent, float) and isinstance(limit, float)
    launched = argv(1) or []
    flag = "--max-budget-usd"
    bound = float(launched[launched.index(flag) + 1]) if flag in launched else None
    assert spent <= limit or (bound is not None and bound <= 0.30 - 0.29 + 1e-9), (spend, launched)
