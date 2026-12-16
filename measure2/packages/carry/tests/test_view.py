"""What a run sees of the record (`view`): the box's copy is made of it."""

from collections.abc import Mapping

import pytest
from carry import view
from record.tree import File, Files

from record_trees import ANSWER, QUESTION, SUPPORTED, judged, render, run

LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}
RECORD = {
    "CLAUDE.md": "How runs work.\n",
    "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
    "q=x/question.yaml": QUESTION,
    "q=x/a=y/answer.yaml": {**ANSWER, "givens": [{"answer": "questions/q=w/a=v"}]},
    "q=x/a=y/run.work.1.yaml": run("work", "w"),
    "q=x/a=z/answer.yaml": ANSWER,
    "q=w/question.yaml": QUESTION,
    **judged("q=w/a=v"),
    "q=w/a=v/answer.yaml": {**ANSWER, "givens": [{"answer": "questions/q=t/a=s"}]},
    "q=t/question.yaml": QUESTION,
    "q=t/a=s/answer.yaml": ANSWER,
    "q=u/question.yaml": QUESTION,
}
GIVEN_ANSWERS = [
    *("q=t/a=s/answer.yaml", "q=w/a=v/answer.yaml", "q=w/a=v/check"),
    *("q=w/a=v/finding.yaml", "q=w/a=v/result.json", "q=w/a=v/verdict.yaml"),
]


def files(spec: Mapping[str, object]) -> Files:
    return {name: File(render(name, content).encode()) for name, content in spec.items()}


def test_a_run_on_an_answer_sees_it_the_question_beside_it_and_its_given_answers_only():
    seen = view.view(files(RECORD), "q=x/a=y", "questions")
    assert sorted(seen) == sorted(
        ["CLAUDE.md", "q=x/question.yaml", "q=x/a=y/answer.yaml", *GIVEN_ANSWERS]
    )


def test_a_run_on_a_question_sees_it_whole_but_its_run_records():
    seen = view.view(files(RECORD), "q=x", "questions")
    assert sorted(seen) == sorted(
        ["CLAUDE.md", "q=x/question.yaml", "q=x/a=y/answer.yaml", "q=x/a=z/answer.yaml"]
        + GIVEN_ANSWERS
    )


SEES = """\
cd "$STANDIN_LOG/.."
find questions -type f | sort > "$STANDIN_LOG/seen"
git show {commit}:d/given.csv > "$STANDIN_LOG/given"
git show {commit}:d/other.csv > "$STANDIN_LOG/other" 2>&1 || echo refused > "$STANDIN_LOG/other"
echo '{events}'
"""


def test_a_run_on_an_answer_whose_question_is_not_beside_it_sees_the_answer_alone():
    seen = view.view(files({"q=x/a=y/answer.yaml": ANSWER}), "q=x/a=y", "")
    assert sorted(seen) == ["q=x/a=y/answer.yaml"]


def seen_by(spec: Mapping[str, object], directory: str, prefix: str = "") -> list[str]:
    return sorted(view.view(files(spec), directory, prefix))


def test_a_run_sees_a_directory_by_its_whole_name_not_by_a_name_that_begins_with_it():
    record = {
        "q=x/question.yaml": QUESTION,
        "q=x/a=y/answer.yaml": ANSWER,
        "q=x/a=yy/answer.yaml": ANSWER,
        "q=xx/question.yaml": QUESTION,
    }
    assert seen_by(record, "q=x/a=y") == ["q=x/a=y/answer.yaml", "q=x/question.yaml"]
    assert seen_by(record, "q=x") == [
        "q=x/a=y/answer.yaml",
        "q=x/a=yy/answer.yaml",
        "q=x/question.yaml",
    ]


def test_a_run_sees_the_trees_claude_md_and_no_other_instructions():
    record = {
        "CLAUDE.md": "x",
        "CLAUDE.local.md": "x",
        "q=x/CLAUDE.md": "x",
        "q=x/question.yaml": QUESTION,
    }
    assert seen_by(record, "q=x") == ["CLAUDE.md", "q=x/CLAUDE.md", "q=x/question.yaml"]


def given(answer: str) -> Mapping[str, object]:
    return {**ANSWER, "givens": [{"answer": answer}]}


def test_a_question_s_given_is_lent_as_an_answer_s_is():
    record = {
        "q=x/question.yaml": {**QUESTION, "givens": [{"answer": "q=w/a=v"}]},
        "q=w/a=v/answer.yaml": ANSWER,
    }
    assert seen_by(record, "q=x") == ["q=w/a=v/answer.yaml", "q=x/question.yaml"]


def test_only_a_question_and_an_answer_name_givens():
    record = {
        "q=x/a=y/answer.yaml": ANSWER,
        "q=x/a=y/notes.yaml": [{"answer": "q=w/a=v"}],
        "q=x/a=y/finding.yaml": {**SUPPORTED, "givens": [{"answer": "q=w/a=v"}]},
        "q=w/a=v/answer.yaml": ANSWER,
    }
    assert seen_by(record, "q=x/a=y") == [
        "q=x/a=y/answer.yaml",
        "q=x/a=y/finding.yaml",
        "q=x/a=y/notes.yaml",
    ]


@pytest.mark.parametrize(
    "answer",
    [
        "[not, a, mapping]\n",
        "42\n",
        "givens: not-a-list\n",
        "givens: [just-a-string, 7]\n",
        "{{{\n",
    ],
    ids=["list", "number", "givens-not-a-list", "givens-not-mappings", "unparsable"],
)
def test_a_record_that_does_not_name_givens_properly_is_skipped_and_the_rest_still_lent(
    answer: str,
):
    record = {
        "q=x/a=y/answer.yaml": answer,
        "q=x/a=z/answer.yaml": given("q=w/a=v"),
        "q=w/a=v/answer.yaml": ANSWER,
    }
    assert seen_by(record, "q=x") == [
        "q=w/a=v/answer.yaml",
        "q=x/a=y/answer.yaml",
        "q=x/a=z/answer.yaml",
    ]


def test_a_given_answer_outside_the_trees_path_in_the_repository_is_not_lent():
    record = {"q=x/a=y/answer.yaml": given("elsewhere/q=w/a=v"), "q=w/a=v/answer.yaml": ANSWER}
    assert seen_by(record, "q=x/a=y", "questions") == ["q=x/a=y/answer.yaml"]
    record = {"q=x/a=y/answer.yaml": given("q=w/a=v"), "q=w/a=v/answer.yaml": ANSWER}
    assert seen_by(record, "q=x/a=y", "questions") == ["q=x/a=y/answer.yaml"]
    assert seen_by(record, "q=x/a=y", "") == ["q=w/a=v/answer.yaml", "q=x/a=y/answer.yaml"]


def test_the_givens_of_a_given_answer_are_lent_and_a_ring_of_givens_ends():
    record = {
        "q=a/a=1/answer.yaml": given("q=b/a=2"),
        "q=b/a=2/answer.yaml": given("q=c/a=3"),
        "q=c/a=3/answer.yaml": given("q=a/a=1"),
        "q=d/a=4/answer.yaml": ANSWER,
    }
    assert seen_by(record, "q=a/a=1") == [
        "q=a/a=1/answer.yaml",
        "q=b/a=2/answer.yaml",
        "q=c/a=3/answer.yaml",
    ]


def test_the_files_given_are_each_a_path_and_a_commit_in_that_order_and_nothing_else():
    record = files(
        {
            "q=x/question.yaml": {
                **QUESTION,
                "givens": [
                    {"path": "d/a.csv", "commit": "abc123"},
                    {"path": "d/b.csv"},
                    {"commit": "def456"},
                    {"path": 7, "commit": "abc123"},
                    "d/c.csv",
                ],
            },
            "q=x/a=y/answer.yaml": {**ANSWER, "givens": [{"path": "d/e.csv", "commit": "789"}]},
            "q=x/a=y/notes.yaml": {"givens": [{"path": "d/f.csv", "commit": "000"}]},
        }
    )
    assert view.given_files(record) == [("d/e.csv", "789"), ("d/a.csv", "abc123")]
