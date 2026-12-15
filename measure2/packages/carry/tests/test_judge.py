"""What the carry takes from a run's copy, and what it drops: `judge`, on file maps alone.

The same scenarios through whole `drive` turns are the driver's `test_carry.py`.
"""

from collections.abc import Mapping

import pytest
from carry import judge as judge_module
from record.derive import Action
from record.tree import File

from record_trees import ACCEPTED, ANSWER, CHECK, QUESTION, SUPPORTED, render


def files(content: Mapping[str, object]) -> dict[str, File]:
    return {
        name: File(render(name, c).encode(), "100755" if name.endswith("check") else "100644")
        for name, c in content.items()
    }


RECORD = files({"q=x/question.yaml": QUESTION, "q=x/a=y/answer.yaml": ANSWER})
FINDING = {"finding.yaml": SUPPORTED, "result.json": {"count": 1}, "check": CHECK}


def judge(
    action: Action, directory: str, added: Mapping[str, object]
) -> tuple[list[str], list[tuple[str, str]]]:
    """What a run on `directory` that `added` files (paths from it) has carried, and dropped."""
    after = {**RECORD, **files({f"{directory}/{n}": c for n, c in added.items()})}
    carried, dropped = judge_module.judge(action, directory, RECORD, after, ())
    return sorted(carried), sorted(dropped)


def test_propose_adds_new_answers_and_its_notes_only():
    added = {
        "a=new/answer.yaml": ANSWER,
        "a=new/notes.yaml": ["n"],
        "notes.yaml": ["n"],
        "a=new/check": CHECK,
        "a=y/notes.yaml": ["into a committed answer"],
    }
    assert judge("propose", "q=x", added) == (
        ["q=x/a=new/answer.yaml", "q=x/a=new/notes.yaml", "q=x/notes.yaml"],
        [("q=x/a=new/check", "not-addable"), ("q=x/a=y/notes.yaml", "not-addable")],
    )


@pytest.mark.parametrize(
    "name",
    [
        ".gitignore",
        "run.work.1.yaml",
        "need.yaml",
        "verdict.yaml",
        "lib/.hidden",
        "q=s/notes.yaml",
        "CLAUDE.md",
        "lib/CLAUDE.local.md",
    ],
)
def test_no_action_adds_a_dot_file_a_run_record_need_instructions_or_another_roles_record(
    name: str,
):
    """A `CLAUDE.md` would be loaded as instructions by every later run started at or below it."""
    carried, dropped = judge("work", "q=x/a=y", {**FINDING, name: "x"})
    assert carried == [f"q=x/a=y/{n}" for n in sorted(FINDING)]
    assert dropped == [(f"q=x/a=y/{name}", "not-addable")]


def test_a_work_run_ending_in_a_finding_carries_the_code_beside_it():
    assert judge("work", "q=x/a=y", {**FINDING, "lib/count.py": "", "notes.yaml": []}) == (
        [f"q=x/a=y/{n}" for n in sorted([*FINDING, "lib/count.py", "notes.yaml"])],
        [],
    )


def test_a_decompose_run_ending_in_sub_questions_carries_them_and_nothing_of_a_finding():
    added = {"q=s/question.yaml": QUESTION, "lib/count.py": "", "notes.yaml": []}
    assert judge("decompose", "q=x/a=y", added) == (
        ["q=x/a=y/notes.yaml", "q=x/a=y/q=s/question.yaml"],
        [("q=x/a=y/lib/count.py", "not-addable")],
    )


def test_a_work_run_that_ends_both_ways_has_neither_carried():
    added = {**FINDING, "q=s/question.yaml": QUESTION, "notes.yaml": []}
    carried, dropped = judge("work", "q=x/a=y", added)
    assert carried == ["q=x/a=y/notes.yaml"]
    assert {reason for _, reason in dropped} == {"two-endings"}
    assert len(dropped) == 4


def test_a_decompose_run_has_no_finding_carried():
    carried, dropped = judge("decompose", "q=x/a=y", FINDING)
    assert (carried, {reason for _, reason in dropped}) == ([], {"not-addable"})


def test_compose_adds_a_finding_and_no_sub_question():
    carried, dropped = judge("compose", "q=x/a=y", {**FINDING, "q=s/question.yaml": QUESTION})
    assert carried == [f"q=x/a=y/{n}" for n in sorted(FINDING)]
    assert dropped == [("q=x/a=y/q=s/question.yaml", "not-addable")]


def test_accept_adds_its_verdict_and_notes_only():
    added = {"verdict.yaml": ACCEPTED, "notes.yaml": [], "finding.yaml": SUPPORTED}
    assert judge("accept", "q=x/a=y", added) == (
        ["q=x/a=y/notes.yaml", "q=x/a=y/verdict.yaml"],
        [("q=x/a=y/finding.yaml", "not-addable")],
    )


def test_a_change_or_removal_of_a_committed_file_is_dropped():
    after = {**files({"q=x/question.yaml": {**QUESTION, "question": "Easier?"}})}
    carried, dropped = judge_module.judge("work", "q=x/a=y", RECORD, after, ())
    assert (carried, dropped) == (
        {},
        [("q=x/a=y/answer.yaml", "removed"), ("q=x/question.yaml", "changed")],
    )


def test_an_ignored_addition_and_a_symlink_are_dropped():
    after = {**RECORD, "q=x/a=y/notes.yaml": File(b"[]"), "q=x/a=y/lib": File(b"/", "120000")}
    ignored = ["q=x/a=y/notes.yaml"]
    _, dropped = judge_module.judge("work", "q=x/a=y", RECORD, after, ignored)
    assert dropped == [("q=x/a=y/lib", "not-addable"), ("q=x/a=y/notes.yaml", "ignored")]


def test_an_addition_that_would_replace_a_committed_file_or_is_not_utf_8_is_dropped():
    record = {**RECORD, **files({"q=x/a=y/notes.yaml": ["n"]})}
    code = {"notes.yaml/t.py": "x", "t-\udcff.py": "x", "t.py": "x"}
    after = {**record, **files({f"q=x/a=y/{n}": c for n, c in {**FINDING, **code}.items()})}
    carried, dropped = judge_module.judge("work", "q=x/a=y", record, after, ())
    assert "q=x/a=y/t.py" in carried
    assert dropped == [
        ("q=x/a=y/notes.yaml/t.py", "not-addable"),
        ("q=x/a=y/t-\udcff.py", "not-addable"),
    ]
