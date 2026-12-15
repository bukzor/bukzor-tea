from collections.abc import Mapping
from pathlib import Path

import pytest

from ratchet import derive, tree
from .ratchet_trees import (
    ACCEPTED,
    ANSWER,
    BROKEN,
    QUESTION,
    REFUTED,
    build,
    holding,
    judged,
    run,
    worked,
)


def load(tmp_path: Path, files: Mapping[str, object]) -> tree.Node:
    return tree.load(build(tmp_path / "questions", files))


def answer_at(root: tree.Node, name: str) -> tree.Node:
    (found,) = [node for node in tree.walk(root) if node.path.name == name]
    return found


def state_of(tmp_path: Path, files: Mapping[str, object]) -> str:
    return derive.answer_state(answer_at(load(tmp_path, files), "a=y"))


def actions(tmp_path: Path, files: Mapping[str, object]) -> list[tuple[str, str]]:
    root = load(tmp_path, files)
    return [
        (action, str(node.path.relative_to(root.path)))
        for action, node in derive.next_actions(root)
    ]


PROPOSED = {"q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER}
DECOMPOSED = {**PROPOSED, "q=x/a=y/q=z/question.yaml": QUESTION}


class TestAnswerState:
    def test_it_is_proposed_with_only_an_answer(self, tmp_path: Path):
        assert state_of(tmp_path, PROPOSED) == "proposed"

    def test_it_is_decomposed_with_sub_questions_and_no_finding(self, tmp_path: Path):
        assert state_of(tmp_path, DECOMPOSED) == "decomposed"

    def test_it_is_worked_with_a_finding_and_no_verdict(self, tmp_path: Path):
        assert state_of(tmp_path, {**PROPOSED, **worked("q=x/a=y")}) == "worked"

    def test_it_holds_when_a_supporting_finding_is_accepted(self, tmp_path: Path):
        assert state_of(tmp_path, holding("q=x/a=y")) == "holds"

    def test_it_fails_when_a_refuting_finding_is_accepted(self, tmp_path: Path):
        assert state_of(tmp_path, {**PROPOSED, **judged("q=x/a=y", REFUTED)}) == "fails"

    def test_it_is_broken_when_the_verdict_says_so(self, tmp_path: Path):
        files = {**PROPOSED, **judged("q=x/a=y", verdict=BROKEN)}
        assert state_of(tmp_path, files) == "broken"

    def test_a_verdict_that_fails_its_schema_counts_for_nothing(self, tmp_path: Path):
        malformed = {**ACCEPTED, "tried": [{"Result": "it matched"}]}
        files = {**PROPOSED, **judged("q=x/a=y", verdict=malformed)}
        assert state_of(tmp_path, files) == "worked"


class TestQuestionState:
    def test_it_is_answered_when_an_answer_holds(self, tmp_path: Path):
        files = {**holding("q=x/a=y"), "q=x/a=w/answer.yaml": ANSWER}
        assert derive.question_state(load(tmp_path, files).children[0]) == "answered"

    def test_it_is_open_while_no_answer_holds(self, tmp_path: Path):
        files = {**PROPOSED, **judged("q=x/a=y", REFUTED)}
        assert derive.question_state(load(tmp_path, files).children[0]) == "open"


class TestNextActions:
    def test_it_accepts_a_worked_answer(self, tmp_path: Path):
        assert actions(tmp_path, {**PROPOSED, **worked("q=x/a=y")}) == [("accept", "q=x/a=y")]

    def test_it_composes_a_decomposed_answer_whose_sub_questions_are_answered(self, tmp_path: Path):
        files = {**PROPOSED, **holding("q=x/a=y/q=z/a=v")}
        assert actions(tmp_path, files) == [("compose", "q=x/a=y")]

    def test_it_works_a_proposed_answer(self, tmp_path: Path):
        assert actions(tmp_path, PROPOSED) == [("work", "q=x/a=y")]

    def test_it_decomposes_a_proposed_answer_to_a_question_with_no_result_form(
        self, tmp_path: Path
    ):
        files = {**PROPOSED, "q=x/question.yaml": {**QUESTION, "result-form": None}}
        assert actions(tmp_path, files) == [("decompose", "q=x/a=y")]

    def test_it_orders_work_and_decompose_alike(self, tmp_path: Path):
        files = {
            **PROPOSED,
            "q=w/question.yaml": {**QUESTION, "result-form": None},
            "q=w/a=y/answer.yaml": ANSWER,
        }
        assert actions(tmp_path, files) == [("decompose", "q=w/a=y"), ("work", "q=x/a=y")]

    def test_it_proposes_for_an_unanswered_question_with_no_live_answer(self, tmp_path: Path):
        files = {**PROPOSED, **judged("q=x/a=y", verdict=BROKEN)}
        assert actions(tmp_path, files) == [("propose", "q=x")]

    def test_it_orders_accept_compose_work_propose_across_the_tree(self, tmp_path: Path):
        files = {
            "q=a/question.yaml": QUESTION,
            "q=b/question.yaml": QUESTION,
            "q=b/a=y/answer.yaml": ANSWER,
            **holding("q=c/a=y/q=z/a=v"),
            "q=c/a=y/answer.yaml": ANSWER,
            "q=d/question.yaml": QUESTION,
            **worked("q=d/a=y"),
        }
        assert actions(tmp_path, files) == [
            ("accept", "q=d/a=y"),
            ("compose", "q=c/a=y"),
            ("work", "q=b/a=y"),
            ("propose", "q=a"),
        ]

    def test_it_lists_nothing_beneath_an_answered_question(self, tmp_path: Path):
        files = {**holding("q=x/a=y"), "q=x/a=w/answer.yaml": ANSWER}
        assert actions(tmp_path, files) == []

    def test_it_lists_nothing_beneath_a_finished_answer(self, tmp_path: Path):
        files = {**PROPOSED, **judged("q=x/a=y", REFUTED), "q=x/a=y/q=z/question.yaml": QUESTION}
        assert actions(tmp_path, files) == [("propose", "q=x")]

    def test_it_names_the_role_that_does_each_action(self):
        assert derive.ROLE == {
            "accept": "accept",
            "compose": "work",
            "work": "work",
            "decompose": "work",
            "propose": "propose",
        }


class TestSpend:
    LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}

    def test_it_sums_every_run_against_the_last_limit(self, tmp_path: Path):
        files = {
            "spend-limit.yaml": [{**self.LIMIT, "tokens": 10}, {**self.LIMIT, "tokens": 1000}],
            "q=x/question.yaml": QUESTION,
            "q=x/run.propose.1.yaml": run("propose", "p", tokens=300),
            "q=x/a=y/answer.yaml": ANSWER,
            "q=x/a=y/run.work.1.yaml": run("work", "w", tokens=200),
        }
        spend = derive.spend(load(tmp_path, files))
        assert spend == {
            **{"unit": "tokens", "limit": 1000, "spent": 500, "remaining": 500},
            **{"tokens": 500, "dollars": 0, "uncosted": 2},
        }

    def test_a_dollar_limit_counts_a_record_without_a_cost_as_zero(self, tmp_path: Path):
        files = {
            "spend-limit.yaml": [{**self.LIMIT, "tokens": 10}, {**self.LIMIT, "dollars": 2}],
            "q=x/question.yaml": QUESTION,
            "q=x/run.propose.1.yaml": run("propose", "p", tokens=300),
            "q=x/a=y/answer.yaml": ANSWER,
            "q=x/a=y/run.work.1.yaml": run("work", "w", tokens=200, dollars=0.5),
        }
        spend = derive.spend(load(tmp_path, files))
        assert spend == {
            **{"unit": "dollars", "limit": 2, "spent": 0.5, "remaining": 1.5},
            **{"tokens": 500, "dollars": 0.5, "uncosted": 1},
        }

    def test_it_has_no_limit_without_a_limit_record(self, tmp_path: Path):
        spend = derive.spend(load(tmp_path, PROPOSED))
        assert spend == {
            **{"unit": None, "limit": None, "spent": 0, "remaining": None},
            **{"tokens": 0, "dollars": 0, "uncosted": 0},
        }

    @pytest.mark.parametrize("bad", [-100, float("nan"), float("-inf")])
    def test_a_bill_or_count_no_run_could_spend_lowers_nothing(self, tmp_path: Path, bad: float):
        files = {
            "spend-limit.yaml": [{**self.LIMIT, "dollars": 2}],
            "q=x/question.yaml": QUESTION,
            "q=x/a=y/answer.yaml": ANSWER,
            "q=x/a=y/run.work.1.yaml": run("work", "w", tokens=200, dollars=0.5),
            "q=x/a=y/run.work.2.yaml": {**run("work", "w", dollars=bad), "tokens": -10},
            "q=x/a=y/run.json": run("work", "w", dollars=0.5),
        }
        spend = derive.spend(load(tmp_path, files))
        assert (spend["dollars"], spend["tokens"], spend["uncosted"]) == (0.5, 200, 1)

    @pytest.mark.parametrize("bad", [float("inf"), float("nan"), -1])
    def test_a_limit_no_run_could_be_held_to_is_none(self, tmp_path: Path, bad: float):
        root = load(tmp_path, {"spend-limit.yaml": [{**self.LIMIT, "dollars": bad}]})
        assert derive.spend(root)["limit"] is None

    @pytest.mark.parametrize("bad", [float("inf"), float("nan"), -1, 0])
    def test_a_budget_no_run_could_be_held_to_is_the_default(self, tmp_path: Path, bad: float):
        root = load(tmp_path, {"q=x/question.yaml": {**QUESTION, "budget-minutes": bad}})
        assert derive.budget_minutes(root.children[0]) == derive.DEFAULT_BUDGET_MINUTES
