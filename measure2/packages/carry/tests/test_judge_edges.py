"""The edges of what the carry adds: the names, the depths and the prefixes that a write set
matches and does not, one addition at a time.

[!DRAFT] agent-authored 2026-12-15, unit 026 (`process-trust.kb/mutation-carry.md`), vetoable.
Each test is of a behaviour that a planted defect in `judge.py` left unnoticed.
"""

from collections.abc import Mapping

import pytest
from carry import judge as judge_module
from record.derive import Action
from record.tree import File

from record_trees import ANSWER, CHECK, QUESTION, SUPPORTED, render

FINDING = {"finding.yaml": SUPPORTED, "result.json": {"count": 1}, "check": CHECK}


def files(content: Mapping[str, object]) -> dict[str, File]:
    return {name: File(render(name, c).encode()) for name, c in content.items()}


COMMITTED = files({"q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER})


def carried_and_dropped(
    action: Action, directory: str, added: Mapping[str, object]
) -> tuple[list[str], list[tuple[str, str]]]:
    """What a run on `directory` that added `added` (paths from it) has carried, and dropped."""
    after = {**COMMITTED, **files({f"{directory}/{n}": c for n, c in added.items()})}
    carried, dropped = judge_module.judge(action, directory, COMMITTED, after, ())
    return sorted(carried), sorted(dropped)


def test_a_work_run_adds_no_other_record_that_a_q_directory_holds():
    added = {**FINDING, "question.yaml": QUESTION}
    assert carried_and_dropped("work", "q=x/a=y", added) == (
        [f"q=x/a=y/{n}" for n in sorted(FINDING)],
        [("q=x/a=y/question.yaml", "not-addable")],
    )


@pytest.mark.parametrize("name", ["q=s", "a=s", "lib/q=s", "lib/a=s/t.py"])
def test_a_work_run_adds_nothing_named_as_a_q_or_a_directory_beside_its_finding(name: str):
    carried, dropped = carried_and_dropped("work", "q=x/a=y", {**FINDING, name: "x"})
    assert carried == [f"q=x/a=y/{n}" for n in sorted(FINDING)]
    assert dropped == [(f"q=x/a=y/{name}", "not-addable")]


def test_a_propose_run_adds_nothing_beneath_a_file_that_its_write_set_names_as_one():
    added = {"notes.yaml/t.py": "x", "a=new/answer.yaml/t.py": "x", "a=new": "x"}
    assert carried_and_dropped("propose", "q=x", added) == (
        [],
        [
            ("q=x/a=new", "not-addable"),
            ("q=x/a=new/answer.yaml/t.py", "not-addable"),
            ("q=x/notes.yaml/t.py", "not-addable"),
        ],
    )


def test_a_propose_run_adds_an_answer_directory_by_its_a_prefix_only():
    added = {"ax/answer.yaml": ANSWER, "a/answer.yaml": ANSWER, "a=ok/answer.yaml": ANSWER}
    assert carried_and_dropped("propose", "q=x", added) == (
        ["q=x/a=ok/answer.yaml"],
        [("q=x/a/answer.yaml", "not-addable"), ("q=x/ax/answer.yaml", "not-addable")],
    )


def test_a_decompose_run_adds_a_sub_question_directory_by_its_q_prefix_only():
    added = {
        "qx/question.yaml": QUESTION,
        "q/question.yaml": QUESTION,
        "q=s/question.yaml": QUESTION,
    }
    assert carried_and_dropped("decompose", "q=x/a=y", added) == (
        ["q=x/a=y/q=s/question.yaml"],
        [("q=x/a=y/q/question.yaml", "not-addable"), ("q=x/a=y/qx/question.yaml", "not-addable")],
    )


def test_a_compose_run_adds_its_notes_beside_its_finding():
    assert carried_and_dropped("compose", "q=x/a=y", {**FINDING, "notes.yaml": ["n"]}) == (
        [f"q=x/a=y/{n}" for n in sorted([*FINDING, "notes.yaml"])],
        [],
    )


def test_a_path_that_is_not_beneath_the_runs_directory_is_never_carried():
    """Even where its name, taken whole, would match: `dd/` is not `d/`."""
    after = {**COMMITTED, **files({"dd/t.py": "x", "d/t.py": "x", "d/finding.yaml": SUPPORTED})}
    carried, dropped = judge_module.judge("work", "d", COMMITTED, after, ())
    assert (sorted(carried), dropped) == (
        ["d/finding.yaml", "d/t.py"],
        [("dd/t.py", "not-addable")],
    )


def test_a_propose_run_adds_an_answer_and_its_notes_and_no_finding_inside_it():
    added = {"a=new/answer.yaml": ANSWER, "a=new/finding.yaml": SUPPORTED, "a=new/need.yaml": "x"}
    assert carried_and_dropped("propose", "q=x", added) == (
        ["q=x/a=new/answer.yaml"],
        [("q=x/a=new/finding.yaml", "not-addable"), ("q=x/a=new/need.yaml", "not-addable")],
    )


@pytest.mark.parametrize("name", [".git/config", "lib/.hidden/t.py", "lib/.t.py", ".t/t.py"])
def test_a_dot_name_at_any_depth_of_an_addition_is_not_addable(name: str):
    carried, dropped = carried_and_dropped("work", "q=x/a=y", {**FINDING, name: "x"})
    assert carried == [f"q=x/a=y/{n}" for n in sorted(FINDING)]
    assert dropped == [(f"q=x/a=y/{name}", "not-addable")]


def test_only_a_file_named_for_instructions_is_refused_not_a_directory_of_that_name():
    """A directory called `CLAUDE.md` is not loaded as instructions, so code under it is code."""
    added = {**FINDING, "CLAUDE.md/t.py": "x", "lib/CLAUDE.md": "x"}
    assert carried_and_dropped("work", "q=x/a=y", added) == (
        [f"q=x/a=y/{n}" for n in sorted([*FINDING, "CLAUDE.md/t.py"])],
        [("q=x/a=y/lib/CLAUDE.md", "not-addable")],
    )


def test_a_committed_file_whose_mode_alone_changed_is_dropped_as_changed():
    after = {
        **COMMITTED,
        "q=x/a=y/answer.yaml": File(COMMITTED["q=x/a=y/answer.yaml"].data, "100755"),
    }
    carried, dropped = judge_module.judge("work", "q=x/a=y", COMMITTED, after, ())
    assert (carried, dropped) == ({}, [("q=x/a=y/answer.yaml", "changed")])


@pytest.mark.parametrize("name", ["result.json", "check", "lib/count.py"])
def test_a_work_run_that_leaves_no_finding_record_has_what_it_left_of_a_finding_dropped(name: str):
    """The mark of the ending is `finding.yaml`; without it the rest is not a finding."""
    assert carried_and_dropped("work", "q=x/a=y", {name: "x", "notes.yaml": []}) == (
        ["q=x/a=y/notes.yaml"],
        [(f"q=x/a=y/{name}", "not-addable")],
    )


def test_a_work_run_that_ends_in_sub_questions_has_loose_finding_files_dropped_not_as_a_second_ending():
    added = {"q=s/question.yaml": QUESTION, "result.json": {}, "lib/count.py": "x"}
    assert carried_and_dropped("work", "q=x/a=y", added) == (
        ["q=x/a=y/q=s/question.yaml"],
        [("q=x/a=y/lib/count.py", "not-addable"), ("q=x/a=y/result.json", "not-addable")],
    )
