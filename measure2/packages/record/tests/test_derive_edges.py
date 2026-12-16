"""What `derive` says where records are missing, invalid or in flight: the edges of `test_derive.py`.

Added by the mutation pass of unit 026 (`process-trust.kb/mutation-record.md`); each test
fails on a defect planted in `derive.py` that the earlier tests did not notice.
"""

from collections.abc import Mapping
from pathlib import Path

import pytest

from record import derive, tree
from record_trees import (
    ACCEPTED,
    ANSWER,
    BROKEN,
    QUESTION,
    REFUTED,
    SUPPORTED,
    build,
    holding,
    judged,
    run,
    worked,
)

PROPOSED = {"q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER}
A = "q=x/a=y"


def load(tmp_path: Path, files: Mapping[str, object]) -> tree.Node:
    return tree.load(build(tmp_path / "questions", files))


def answer(root: tree.Node) -> tree.Node:
    (found,) = [node for node in tree.walk(root) if node.path.name == "a=y"]
    return found


def actions(root: tree.Node) -> list[tuple[str, str]]:
    return [(a, str(n.path.relative_to(root.path))) for a, n in derive.next_actions(root)]


class TestAnAnswerRestsOnlyOnRecordsThatObeyTheirSchemas:
    def test_an_accepted_finding_that_is_invalid_is_no_finding(self, tmp_path: Path):
        """Accepted, and a `finding` of `supported`, but no summary: not a finding, so not held."""
        files = {**PROPOSED, **judged(A), f"{A}/finding.yaml": {"finding": "supported"}}
        assert derive.answer_state(answer(load(tmp_path, files))) == "proposed"

    def test_a_refuting_finding_that_is_invalid_does_not_make_the_answer_fail(self, tmp_path: Path):
        files = {**PROPOSED, **judged(A, REFUTED), f"{A}/finding.yaml": {"finding": "refuted"}}
        assert derive.answer_state(answer(load(tmp_path, files))) == "proposed"

    def test_a_broken_verdict_that_is_invalid_is_no_verdict(self, tmp_path: Path):
        files = {**PROPOSED, **judged(A), f"{A}/verdict.yaml": {"verdict": "broken"}}
        assert derive.answer_state(answer(load(tmp_path, files))) == "worked"

    def test_an_accepted_verdict_that_is_invalid_does_not_hold_the_answer(self, tmp_path: Path):
        files = {**PROPOSED, **judged(A), f"{A}/verdict.yaml": {**ACCEPTED, "check-exit": 1}}
        assert derive.answer_state(answer(load(tmp_path, files))) == "worked"

    def test_an_unparseable_finding_is_no_finding(self, tmp_path: Path):
        files = {**PROPOSED, **judged(A), f"{A}/finding.yaml": "[unclosed\n"}
        assert derive.answer_state(answer(load(tmp_path, files))) == "proposed"

    def test_a_finding_that_is_not_a_mapping_is_no_finding(self, tmp_path: Path):
        files = {**PROPOSED, **judged(A), f"{A}/finding.yaml": ["supported"]}
        assert derive.answer_state(answer(load(tmp_path, files))) == "proposed"


class TestWhatIsReady:
    def test_a_broken_answers_open_sub_question_is_not_worked_on(self, tmp_path: Path):
        files = {
            **PROPOSED,
            **judged(A, verdict=BROKEN),
            f"{A}/q=z/question.yaml": QUESTION,
            f"{A}/q=z/a=v/answer.yaml": ANSWER,
        }
        assert actions(load(tmp_path, files)) == [("propose", "q=x")]

    def test_an_answer_that_holds_has_nothing_ready_beneath_it(self, tmp_path: Path):
        files = {**holding(A), f"{A}/q=z/question.yaml": QUESTION}
        assert list(derive.ready(answer(load(tmp_path, files)))) == []

    def test_a_question_without_a_result_form_key_is_not_underdefined(self, tmp_path: Path):
        question = {k: v for k, v in QUESTION.items() if k != "result-form"}
        files = {**PROPOSED, "q=x/question.yaml": question}
        assert actions(load(tmp_path, files)) == [("work", A)]

    def test_a_result_form_that_is_present_is_not_underdefined(self, tmp_path: Path):
        assert derive.underdefined(load(tmp_path, PROPOSED).children[0]) is False
        files = {**PROPOSED, "q=x/question.yaml": {**QUESTION, "result-form": None}}
        assert derive.underdefined(load(tmp_path / "2", files).children[0]) is True

    def test_a_decomposed_answer_is_composed_only_once_every_sub_question_is_answered(
        self, tmp_path: Path
    ):
        files = {
            **PROPOSED,
            **holding(f"{A}/q=z/a=v"),
            f"{A}/q=w/question.yaml": QUESTION,
        }
        assert actions(load(tmp_path, files)) == [("propose", f"{A}/q=w")]

    def test_a_worked_answer_keeps_a_question_from_being_proposed_for(self, tmp_path: Path):
        files = {**PROPOSED, **worked(A)}
        assert actions(load(tmp_path, files)) == [("accept", A)]

    def test_a_decomposed_answer_keeps_a_question_from_being_proposed_for(self, tmp_path: Path):
        files = {**PROPOSED, f"{A}/q=z/question.yaml": QUESTION}
        assert actions(load(tmp_path, files)) == [("propose", f"{A}/q=z")]

    def test_a_proposed_answer_keeps_a_question_from_being_proposed_for(self, tmp_path: Path):
        assert actions(load(tmp_path, PROPOSED)) == [("work", A)]

    def test_a_question_with_one_dead_and_one_live_answer_is_not_proposed_for(self, tmp_path: Path):
        files = {
            **PROPOSED,
            **judged("q=x/a=w", REFUTED),
        }
        assert actions(load(tmp_path, files)) == [("work", A)]


class TestAStalledAction:
    """`stalled`: the last two runs of the role on the node saw it as it is now."""

    @staticmethod
    def seen(tmp_path: Path, saws: Mapping[str, object], role: str = "work") -> tree.Node:
        """`a=y`, proposed, with run records of `role` numbered by `saws`' keys; "NOW" is its digest."""
        files: dict[str, object] = dict(PROPOSED)
        now = answer(load(tmp_path / "bare", files)).digest
        for n, saw in saws.items():
            record = {**run(role, f"agent-{n}"), "saw": now if saw == "NOW" else saw}
            if saw is None:
                record = run(role, f"agent-{n}")
            files[f"{A}/run.{role}.{n}.yaml"] = record
        return answer(load(tmp_path / "with", files))

    def test_two_runs_that_saw_it_as_it_is_stall_it(self, tmp_path: Path):
        node = self.seen(tmp_path, {"1": "NOW", "2": "NOW"})
        assert derive.stalled("work", node)

    def test_one_run_does_not(self, tmp_path: Path):
        assert not derive.stalled("work", self.seen(tmp_path, {"1": "NOW"}))

    def test_two_runs_one_of_which_saw_something_else_do_not(self, tmp_path: Path):
        assert not derive.stalled("work", self.seen(tmp_path, {"1": "NOW", "2": "old"}))
        assert not derive.stalled("work", self.seen(tmp_path / "b", {"1": "old", "2": "NOW"}))

    def test_a_run_with_no_saw_never_counts(self, tmp_path: Path):
        assert not derive.stalled("work", self.seen(tmp_path, {"1": "NOW", "2": None}))

    def test_only_the_last_two_runs_count(self, tmp_path: Path):
        assert derive.stalled("work", self.seen(tmp_path, {"1": "old", "2": "NOW", "3": "NOW"}))
        assert not derive.stalled(
            "work", self.seen(tmp_path / "b", {"1": "NOW", "2": "NOW", "3": "old"})
        )

    def test_runs_are_ordered_by_their_number_not_their_name(self, tmp_path: Path):
        """`run.work.10` is later than `run.work.9`, though its name sorts before."""
        stalled = {"2": "old", "9": "NOW", "10": "NOW"}
        assert derive.stalled("work", self.seen(tmp_path, stalled))
        fresh = {"2": "NOW", "9": "NOW", "10": "old"}
        assert not derive.stalled("work", self.seen(tmp_path / "b", fresh))

    def test_the_runs_of_another_role_do_not_count(self, tmp_path: Path):
        node = self.seen(tmp_path, {"1": "NOW", "2": "NOW"}, role="accept")
        assert not derive.stalled("work", node)
        assert derive.stalled("accept", node)

    def test_an_addition_to_the_node_releases_it(self, tmp_path: Path):
        files: dict[str, object] = {**PROPOSED}
        now = answer(load(tmp_path / "bare", files)).digest
        files[f"{A}/run.work.1.yaml"] = {**run("work", "a"), "saw": now}
        files[f"{A}/run.work.2.yaml"] = {**run("work", "b"), "saw": now}
        assert derive.stalled("work", answer(load(tmp_path / "1", files)))
        files[f"{A}/notes.yaml"] = ["the owner's note"]
        assert not derive.stalled("work", answer(load(tmp_path / "2", files)))

    @pytest.mark.parametrize("role", ["work", "accept"])
    def test_next_leaves_a_stalled_action_to_stalled_actions(self, tmp_path: Path, role: str):
        """Two stalled `work` runs hold back `work`; stalled runs of another role do not."""
        files: dict[str, object] = dict(PROPOSED)
        now = answer(load(tmp_path / "bare", files)).digest
        for n in "12":
            files[f"{A}/run.{role}.{n}.yaml"] = {**run(role, f"agent-{n}"), "saw": now}
        root = load(tmp_path / "with", files)
        if role == "work":
            assert actions(root) == []
            assert [(a, n.path.name) for a, n in derive.stalled_actions(root)] == [("work", "a=y")]
        else:
            assert actions(root) == [("work", A)]
            assert derive.stalled_actions(root) == []


class TestSpendAtTheEdges:
    LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}

    def test_a_limit_of_zero_is_a_limit_and_leaves_nothing(self, tmp_path: Path):
        spend = derive.spend(load(tmp_path, {"spend-limit.yaml": [{**self.LIMIT, "tokens": 0}]}))
        assert (spend["unit"], spend["limit"], spend["remaining"]) == ("tokens", 0, 0)

    def test_a_limit_that_is_a_bool_is_none(self, tmp_path: Path):
        row = {**self.LIMIT, "tokens": True}
        assert derive.spend(load(tmp_path, {"spend-limit.yaml": [row]}))["limit"] is None

    def test_a_float_token_count_spends_nothing(self, tmp_path: Path):
        files = {
            "q=x/question.yaml": QUESTION,
            "q=x/run.propose.1.yaml": {**run("propose", "p"), "tokens": 1.5},
        }
        assert derive.spend(load(tmp_path, files))["tokens"] == 0

    def test_a_record_marked_uncosted_is_counted_even_with_a_cost(self, tmp_path: Path):
        files = {
            "q=x/question.yaml": QUESTION,
            "q=x/run.propose.1.yaml": {**run("propose", "p", dollars=1.0), "uncosted": True},
            "q=x/run.propose.2.yaml": run("propose", "p", dollars=1.0),
        }
        assert derive.spend(load(tmp_path, files))["uncosted"] == 1

    def test_the_last_row_of_the_limit_is_in_force(self, tmp_path: Path):
        rows = [{**self.LIMIT, "dollars": 5}, {**self.LIMIT, "tokens": 70}]
        spend = derive.spend(load(tmp_path, {"spend-limit.yaml": rows}))
        assert (spend["unit"], spend["limit"]) == ("tokens", 70)

    def test_a_row_naming_no_unit_leaves_no_limit(self, tmp_path: Path):
        rows = [{**self.LIMIT, "tokens": 70}, dict(self.LIMIT)]
        assert derive.spend(load(tmp_path, {"spend-limit.yaml": rows}))["limit"] is None

    def test_an_empty_limit_file_leaves_no_limit(self, tmp_path: Path):
        assert derive.spend(load(tmp_path, {"spend-limit.yaml": []}))["limit"] is None

    def test_a_limit_file_that_is_not_a_list_leaves_no_limit(self, tmp_path: Path):
        spend = derive.spend(load(tmp_path, {"spend-limit.yaml": {"tokens": 5}}))
        assert spend["limit"] is None

    def test_dollars_are_summed_to_a_millionth(self, tmp_path: Path):
        files = {
            "q=x/question.yaml": QUESTION,
            "q=x/run.propose.1.yaml": run("propose", "p", dollars=0.1234564),
            "q=x/run.propose.2.yaml": run("propose", "p", dollars=0.0000004),
        }
        assert derive.spend(load(tmp_path, files))["dollars"] == 0.123457

    def test_a_budget_of_a_question_that_asks_for_one_is_kept(self, tmp_path: Path):
        files = {"q=x/question.yaml": {**QUESTION, "budget-minutes": 7.5}}
        assert derive.budget_minutes(load(tmp_path, files).children[0]) == 7.5
        assert derive.budget_minutes(load(tmp_path / "2", PROPOSED).children[0]) == 30


class TestTotalOverAnyTree:
    """`derive` answers over a tree that lint would fail, so `status` and `next` still work."""

    def test_a_question_holding_a_question_is_still_open_and_still_proposed_for(
        self, tmp_path: Path
    ):
        files = {"q=x/question.yaml": QUESTION, "q=x/q=z/question.yaml": QUESTION}
        root = load(tmp_path, files)
        assert derive.question_state(root.children[0]) == "open"
        assert actions(root) == [("propose", "q=x"), ("propose", "q=x/q=z")]

    def test_a_record_that_is_not_a_mapping_has_no_fields(self, tmp_path: Path):
        files = {"q=x/question.yaml": ["not", "a", "mapping"], "q=x/a=y/answer.yaml": ANSWER}
        root = load(tmp_path, files)
        question = root.children[0]
        assert derive.field(question, "question.yaml", "result-form") is None
        assert derive.underdefined(question) is False
        assert derive.budget_minutes(question) == derive.DEFAULT_BUDGET_MINUTES
        assert actions(root) == [("work", A)]

    def test_a_run_record_that_is_not_a_mapping_spends_nothing_and_is_not_uncosted(
        self, tmp_path: Path
    ):
        files = {
            "q=x/question.yaml": QUESTION,
            "q=x/run.propose.1.yaml": ["not a mapping"],
            "q=x/run.propose.2.yaml": run("propose", "p", dollars=0.5),
        }
        spend = derive.spend(load(tmp_path, files))
        assert (spend["tokens"], spend["dollars"], spend["uncosted"]) == (100, 0.5, 0)

    @pytest.mark.parametrize("flag", [1, "yes", "true", 0, False, None])
    def test_only_the_marker_true_marks_a_record_uncosted(self, tmp_path: Path, flag: object):
        files = {
            "q=x/question.yaml": QUESTION,
            "q=x/run.propose.1.yaml": {**run("propose", "p", dollars=1.0), "uncosted": flag},
        }
        assert derive.spend(load(tmp_path, files))["uncosted"] == 0

    def test_a_limit_row_naming_both_units_is_in_tokens(self, tmp_path: Path):
        row = {"by": "o", "at": "t", "ground": "g", "tokens": 5, "dollars": 9}
        spend = derive.spend(load(tmp_path, {"spend-limit.yaml": [row]}))
        assert (spend["unit"], spend["limit"]) == ("tokens", 5)

    def test_run_records_are_listed_in_the_order_of_their_names_within_a_node(self):
        names = ["run.work.2.yaml", "run.accept.1.yaml", "run.work.10.yaml", "run.work.1.yaml"]
        files = {f"q=x/a=y/{n}": tree.File(b"role: x\n") for n in names}
        files["q=x/a=y/answer.yaml"] = tree.File(b"a: 1\n")
        files["q=w/run.propose.1.yaml"] = tree.File(b"role: x\n")
        root = tree.from_files(Path("r"), dict(reversed(list(files.items()))))
        assert [(n.path.name, name) for n, name in derive.run_records(root)] == [
            ("q=w", "run.propose.1.yaml"),
            ("a=y", "run.accept.1.yaml"),
            ("a=y", "run.work.1.yaml"),
            ("a=y", "run.work.10.yaml"),
            ("a=y", "run.work.2.yaml"),
        ]
