"""`STALL_AFTER_TWO`: an action whose last two runs saw its node as it is now is not offered.

Real git, real lint, a scripted `claude` (`test_drive`). `attack_a_empty_run_is_relaunched` and
`attack_b_no_known_end` assert that the second turn does not relaunch the action, and that all
three turns launch work and one exits nonzero; the claim lets a second, fresh run and stops
offering the action after it, so those two stay red on their own fixtures, and the tests
here are the evidence that a third empty run is not launched and that the stall is listed.
"""

from collections.abc import Mapping
from pathlib import Path

import pytest
from ratchet import derive, tree as tree_module

from .ratchet_trees import ANSWER, CHECK, QUESTION, SUPPORTED, build, commit_all, run
from .test_drive import LAUNCHED, LIMIT, PROPOSED, RESULT, Put, argv, cli_lines
from .test_drive import committed, drive, script, step, stops, tree
from .test_drive import put as put  # the fixture

A = "questions/q=x/a=y"
STALLED = {"action": "work", "role": "work", "path": A}
TREES: Mapping[str, tuple[Mapping[str, object], str]] = {
    "propose": (
        {"spend-limit.yaml": PROPOSED["spend-limit.yaml"], "q=x/question.yaml": QUESTION},
        "questions/q=x",
    ),
    "work": (PROPOSED, A),
}


@pytest.mark.parametrize("role", sorted(TREES))
def test_a_third_empty_run_is_not_launched_and_the_stall_is_listed(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], role: str
):
    """The attacks' fixtures, with what the claim holds: two runs, then the stall."""
    files, path = TREES[role]
    _ = tree(tmp_path, files)
    script(step(), step(), step())
    turns = [drive(capsys) for _ in range(3)]
    assert [(code, lines[0].get("ran")) for code, lines in turns[:2]] == [(0, role)] * 2
    assert turns[2] == (
        1,
        [{"stop": "nothing-ready", "stalled": [{"action": role, "role": role, "path": path}]}],
    )
    assert argv(3) is None
    _, runs = cli_lines(capsys, "runs")
    assert len(runs) == 2
    _, ready = cli_lines(capsys, "next")
    assert ready == []


def test_runs_that_fail_stall_the_action_with_no_stop_on_the_way(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    # Costed: a failed run with no bill is charged all that was left, and ends the limit.
    script(step(events=[*LAUNCHED, RESULT], status=1), step(events=[*LAUNCHED, RESULT], status=1))
    turns = [drive(capsys) for _ in range(3)]
    assert [(code, stops(lines)) for code, lines in turns] == [
        (0, [None]),
        (0, [None]),
        (1, ["nothing-ready"]),
    ]
    assert turns[2][1][0]["stalled"] == [STALLED]
    _, runs = cli_lines(capsys, "runs")
    assert len(runs) == 2  # the run that printed no result is counted, as `attack_b_crashed` asks


def test_a_note_added_to_the_node_releases_the_stall(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(), step(), step())
    _ = [drive(capsys) for _ in range(2)]
    assert drive(capsys)[1][0]["stop"] == "nothing-ready"
    _ = build(tmp_path / "questions", {"q=x/a=y/notes.yaml": ["The owner's note."]})
    _ = commit_all(tmp_path, "owner's note")
    code, lines = drive(capsys)
    assert (code, lines[0].get("ran")) == (0, "work")
    assert argv(3) is not None


def test_a_run_record_is_not_part_of_what_a_run_saw(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(), step())
    _ = [drive(capsys) for _ in range(2)]
    _, runs = cli_lines(capsys, "runs")
    node = tree_module.committed(tmp_path / "questions")
    (answer,) = [n for n in tree_module.walk(node) if n.path.name == "a=y"]
    assert [r["saw"] for r in runs] == [answer.digest] * 2
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"


def test_other_ready_work_goes_first_and_the_stall_is_listed_only_when_nothing_is_left(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    both = {**PROPOSED, "q=x/a=z/answer.yaml": ANSWER}
    _ = tree(tmp_path, both)
    script(*[step()] * 4)
    turns = [drive(capsys) for _ in range(5)]
    paths = [lines[0].get("path") for _, lines in turns[:4]]
    assert paths == [A, A, A.replace("a=y", "a=z"), A.replace("a=y", "a=z")]
    assert turns[4][1][0]["stalled"] == [
        STALLED,
        {**STALLED, "path": A.replace("a=y", "a=z")},
    ]


def test_a_run_whose_whole_ending_is_dropped_is_one_more_run_that_left_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """A finding where only sub-questions may end the work (unit 011's open question): no stop,
    exit 0, a record that says what was dropped; the second such run stalls the action."""
    question = {**QUESTION, "result-form": None}
    spend = [{**LIMIT, "tokens": 1_000_000}]
    _ = tree(
        tmp_path,
        {"spend-limit.yaml": spend, "q=x/question.yaml": question, "q=x/a=y/answer.yaml": ANSWER},
    )
    finding = {
        f"{A}/finding.yaml": SUPPORTED,
        f"{A}/result.json": {"count": 1},
        f"{A}/check": CHECK,
    }
    script(step(finding), step(finding), step(finding))
    turns = [drive(capsys) for _ in range(3)]
    assert [(code, stops(lines)) for code, lines in turns] == [
        (0, [None]),
        (0, [None]),
        (1, ["nothing-ready"]),
    ]
    _, runs = cli_lines(capsys, "runs")
    assert {d["reason"] for d in runs[-1]["dropped"]} == {"not-addable"}  # pyright: ignore
    assert argv(3) is None


def runs_of(role: str, *saws: object) -> Mapping[str, object]:
    return {
        f"q=x/a=y/run.{role}.{n}.yaml": {**run(role, f"r{n}"), "saw": s} for n, s in saws_(saws)
    }


def saws_(saws: tuple[object, ...]) -> list[tuple[int, object]]:
    return [(n, s) for n, s in enumerate(saws, 1) if s is not None]


def stalled(tmp_path: Path, files: Mapping[str, object], role: derive.Role = "work") -> bool:
    root = tree_module.load(build(tmp_path / "questions", {**PROPOSED, **files}))
    (answer,) = [n for n in tree_module.walk(root) if n.path.name == "a=y"]
    return derive.stalled(role, answer)


def digest_of_answer(tmp_path: Path) -> str:
    root = tree_module.load(build(tmp_path / "questions", PROPOSED))
    (answer,) = [n for n in tree_module.walk(root) if n.path.name == "a=y"]
    return answer.digest


class TestStalled:
    def test_two_runs_that_saw_the_node_as_it_is_stall_it(self, tmp_path: Path):
        d = digest_of_answer(tmp_path)
        assert stalled(tmp_path, runs_of("work", d, d))

    def test_one_run_does_not(self, tmp_path: Path):
        d = digest_of_answer(tmp_path)
        assert not stalled(tmp_path, runs_of("work", d))

    def test_a_run_that_saw_another_node_ends_the_run_of_two(self, tmp_path: Path):
        d = digest_of_answer(tmp_path)
        assert not stalled(tmp_path, runs_of("work", d, "other", d))
        assert stalled(tmp_path, runs_of("work", "other", d, d))

    def test_a_run_without_saw_never_counts(self, tmp_path: Path):
        d = digest_of_answer(tmp_path)
        files = {**runs_of("work", d), "q=x/a=y/run.work.2.yaml": run("work", "by-hand")}
        assert not stalled(tmp_path, files)

    def test_only_the_runs_of_the_actions_role_count(self, tmp_path: Path):
        d = digest_of_answer(tmp_path)
        files = {**runs_of("work", d), **runs_of("accept", d)}
        assert not stalled(tmp_path, files)
        assert not stalled(tmp_path, runs_of("accept", d, d), "work")

    def test_a_file_beneath_the_node_changes_what_it_is(self, tmp_path: Path):
        d = digest_of_answer(tmp_path)
        deeper = {"q=x/a=y/q=s/question.yaml": QUESTION}
        assert not stalled(tmp_path, {**runs_of("work", d, d), **deeper})

    def test_a_run_record_beneath_the_node_does_not(self, tmp_path: Path):
        d = digest_of_answer(tmp_path)
        elsewhere = {"q=x/a=y/q=s/question.yaml": QUESTION}
        before = stalled(tmp_path, {**runs_of("work", d, d), **elsewhere})
        assert before is False
        assert stalled(
            tmp_path / "again",
            {**runs_of("work", d, d), "q=x/a=y/run.accept.1.yaml": run("accept", "a")},
        )
