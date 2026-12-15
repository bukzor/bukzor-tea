"""What a run sees of the record (`view`): the box's copy is made of it."""

from collections.abc import Mapping

from carry import view
from record.tree import File, Files

from record_trees import ANSWER, QUESTION, judged, render, run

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
