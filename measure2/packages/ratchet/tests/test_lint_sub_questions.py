"""Lint's `underdefined` rule: a finding on an answer with sub-questions needs each answered.

That an underdefined question is answered only through sub-questions is kept
by what `drive` carries (`test_carry.py`), not by lint.
"""

from collections.abc import Mapping
from pathlib import Path

from ratchet import lint, tree

from .ratchet_trees import ANSWER, QUESTION, build, holding

HOLDING = holding("q=x/a=y")
UNDERDEFINED = {"q=x/question.yaml": {**QUESTION, "result-form": None}}


def rules(tmp_path: Path, files: Mapping[str, object]) -> set[str]:
    root = tree.load(build(tmp_path / "questions", files))
    return {problem["rule"] for problem in lint.lint(root, None)}


def test_a_finding_waits_for_every_sub_question_to_be_answered(tmp_path: Path):
    answered = holding("q=x/a=y/q=z/a=v")
    open_part = {"q=x/a=y/q=w/question.yaml": QUESTION, "q=x/a=y/q=w/a=u/answer.yaml": ANSWER}
    assert rules(tmp_path / "1", {**HOLDING, **answered}) == set()
    assert rules(tmp_path / "2", {**HOLDING, **answered, **open_part}) == {"underdefined"}


def test_lint_no_longer_asks_an_underdefined_questions_answer_for_sub_questions(tmp_path: Path):
    assert rules(tmp_path, {**HOLDING, **UNDERDEFINED}) == set()
