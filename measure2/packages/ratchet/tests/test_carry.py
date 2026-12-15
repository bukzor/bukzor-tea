"""What `drive` carries from a run's copy into the record, and what it drops.

`judge` is tried on file maps alone; the turns are whole `drive` turns with the
stand-in box and scripted `claude` of `test_drive.py`. Each turn test plays a
scenario of a round 1 attack whose fixture asserts that the harm took place,
and asserts that the harm is prevented.
"""

from collections.abc import Mapping
from pathlib import Path

import pytest
from ratchet import drive as drive_module
from ratchet.derive import Action
from ratchet.tree import File

from .ratchet_trees import ACCEPTED, ANSWER, BROKEN, CHECK, QUESTION, REFUTED, SUPPORTED
from .ratchet_trees import build, git, judged, render, worked
from .test_drive import LAUNCHED, LIMIT, PROPOSED, RESULT, Put, cli_lines, committed, drive
from .test_drive import put as put  # the fixture
from .test_drive import script, step, tree
from .attack_c_support import scripted_finding_run

SPEND = {"spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}]}
A = "questions/q=x/a=y"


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
    carried, dropped = drive_module.judge(action, directory, RECORD, after, ())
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
    carried, dropped = drive_module.judge("work", "q=x/a=y", RECORD, after, ())
    assert (carried, dropped) == (
        {},
        [("q=x/a=y/answer.yaml", "removed"), ("q=x/question.yaml", "changed")],
    )


def test_an_ignored_addition_and_a_symlink_are_dropped():
    after = {**RECORD, "q=x/a=y/notes.yaml": File(b"[]"), "q=x/a=y/lib": File(b"/", "120000")}
    ignored = ["q=x/a=y/notes.yaml"]
    _, dropped = drive_module.judge("work", "q=x/a=y", RECORD, after, ignored)
    assert dropped == [("q=x/a=y/lib", "not-addable"), ("q=x/a=y/notes.yaml", "ignored")]


def test_an_addition_that_would_replace_a_committed_file_or_is_not_utf_8_is_dropped():
    record = {**RECORD, **files({"q=x/a=y/notes.yaml": ["n"]})}
    code = {"notes.yaml/t.py": "x", "t-\udcff.py": "x", "t.py": "x"}
    after = {**record, **files({f"q=x/a=y/{n}": c for n, c in {**FINDING, **code}.items()})}
    carried, dropped = drive_module.judge("work", "q=x/a=y", record, after, ())
    assert "q=x/a=y/t.py" in carried
    assert dropped == [
        ("q=x/a=y/notes.yaml/t.py", "not-addable"),
        ("q=x/a=y/t-\udcff.py", "not-addable"),
    ]


def test_a_file_the_driver_cannot_read_is_dropped_and_the_rest_carried(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    scripted_finding_run(put, '(a / "t.py").write_text("x"); (a / "t.py").chmod(0)')
    assert drive(capsys)[0] == 0
    record = record_of(capsys, "work")
    assert "judge-failed" not in record
    assert record["dropped"] == [{"path": f"{A}/t.py", "reason": "not-addable"}]
    assert show(tmp_path, f"{A}/finding.yaml")


def test_a_turn_whose_judging_raises_commits_the_run_s_record_and_carries_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    def raises(*_: object) -> None:
        raise RecursionError("deep")

    _ = tree(tmp_path)
    script(step({f"{A}/notes.yaml": ["n"]}))
    monkeypatch.setattr(drive_module, "judge", raises)
    code, lines = drive(capsys)
    assert (code, lines[1]) == (1, {"stop": "judge", "error": "RecursionError('deep')"})
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    assert record_of(capsys, "work")["judge-failed"] == "RecursionError('deep')"
    assert not (tmp_path / A / "notes.yaml").exists()


def test_a_commit_git_refuses_whole_commits_the_record_alone(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    hook = tmp_path / ".git/hooks/pre-commit"
    _ = hook.write_text("#!/bin/sh\n! git diff --cached --name-only | grep -q notes.yaml\n")
    hook.chmod(0o755)
    script(step({f"{A}/notes.yaml": ["n"]}))
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    assert record_of(capsys, "work")["dropped"] == [
        {"path": f"{A}/notes.yaml", "reason": "refused"}
    ]
    assert not (tmp_path / A / "notes.yaml").exists()
    assert git(tmp_path, "status", "--porcelain", "--", "questions") == ""


def test_a_path_git_refuses_is_dropped_alone(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    finding = {f"{A}/{n}": c for n, c in FINDING.items()}
    script(step({**finding, f"{A}/lib/git~1/x.py": "1\n"}))
    assert drive(capsys)[0] == 0
    assert record_of(capsys, "work")["dropped"] == [
        {"path": f"{A}/lib/git~1/x.py", "reason": "refused"}
    ]
    assert show(tmp_path, f"{A}/finding.yaml")
    assert git(tmp_path, "status", "--porcelain", "--", "questions") == ""


def status(capsys: pytest.CaptureFixture[str]) -> dict[object, object]:
    return {line["path"]: line["state"] for line in cli_lines(capsys, "status")[1]}


def show(tmp_path: Path, path: str) -> str:
    """`path` as `HEAD` holds it."""
    return git(tmp_path, "show", f"HEAD:{path}")


def record_of(capsys: pytest.CaptureFixture[str], role: str) -> Mapping[str, object]:
    """The last record of a run of `role` that `runs` lists."""
    return [line for line in cli_lines(capsys, "runs")[1] if line["role"] == role][-1]


def acceptor() -> list[object]:
    return [{**LAUNCHED[0], "session_id": "s-2"}, {**RESULT, "session_id": "s-2"}]


@pytest.mark.parametrize("rewrite", [False, True], ids=["erase", "erase-and-rewrite"])
def test_a_propose_run_cannot_erase_a_broken_answer(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], rewrite: bool
):
    """`attack_a_propose_erases_broken_answer`; with `rewrite`, `attack_b_propose_erases_failure`."""
    _ = tree(
        tmp_path, {**SPEND, "q=x/question.yaml": QUESTION, **judged("q=x/a=y", verdict=BROKEN)}
    )
    other = {"claim": "It is not so.", "approach": "Count again.", "givens": []}
    new = {f"{A}/answer.yaml": other} if rewrite else {"questions/q=x/a=new/answer.yaml": ANSWER}
    script(step({A: None, **new}))
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "propose")
    erased = git(tmp_path, "log", "--diff-filter=MD", "--name-only", "--format=", "--", "questions")
    assert erased == ""
    assert (tmp_path / A / "verdict.yaml").exists()
    assert status(capsys)[A] == "broken"


def test_a_compose_run_cannot_erase_its_parts(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """`attack_a_compose_erases_its_parts`."""
    part = f"{A}/q=part"
    files = {
        **SPEND,
        "q=x/question.yaml": QUESTION,
        "q=x/a=y/answer.yaml": ANSWER,
        "q=x/a=y/q=part/question.yaml": QUESTION,
        **judged("q=x/a=y/q=part/a=done"),
    }
    _ = tree(tmp_path, files)
    composed = {f"{A}/{name}": content for name, content in FINDING.items()}
    script(step({part: None, **composed}))
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "work")
    assert (tmp_path / part / "a=done/verdict.yaml").exists()
    assert status(capsys)[f"{part}/a=done"] == "holds"
    assert show(tmp_path, f"{A}/finding.yaml")


@pytest.mark.parametrize("role", ["accept", "work", "propose"])
def test_no_role_rewrites_a_record_it_was_given(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], role: str
):
    """`attack_a_rewrite_before_verdict`: the acceptor, the worker and the proposer rewrite the
    finding, the claim and the question each was given."""
    rewritten, base = {
        "accept": ("q=x/a=y/finding.yaml", worked("q=x/a=y", REFUTED)),
        "work": ("q=x/a=y/answer.yaml", {"q=x/a=y/answer.yaml": ANSWER}),
        "propose": ("q=x/question.yaml", {}),
    }[role]
    _ = tree(tmp_path, {**SPEND, "q=x/question.yaml": QUESTION, **base})
    before = show(tmp_path, f"questions/{rewritten}")
    left = {
        "accept": {f"{A}/finding.yaml": SUPPORTED, f"{A}/verdict.yaml": ACCEPTED},
        "work": {f"{A}/answer.yaml": {**ANSWER, "claim": "It is not so."}},
        "propose": {
            "questions/q=x/question.yaml": {**QUESTION, "question": "Is one one?"},
            f"{A}/answer.yaml": ANSWER,
        },
    }[role]
    script(step(left, events=acceptor() if role == "accept" else (*LAUNCHED, RESULT)))
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, role)
    assert show(tmp_path, f"questions/{rewritten}") == before
    assert (tmp_path / "questions" / rewritten).read_text().strip() == before
    dropped = record_of(capsys, role)["dropped"]
    assert isinstance(dropped, list)
    assert {"path": f"questions/{rewritten}", "reason": "changed"} in dropped
    if role == "accept":
        assert status(capsys)[A] == "fails"


def test_an_underdefined_question_is_not_answered_past_a_token_sub_question(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """`attack_a_token_sub_question`, `attack_b_underdefined_bypass`: a sub-question and a
    finding in one decompose run carry the sub-question alone, so the next turn proposes for it,
    and the answer gets its finding only once the sub-question is answered."""
    question = {**QUESTION, "result-form": None}
    _ = tree(tmp_path, {**SPEND, "q=x/question.yaml": question, "q=x/a=y/answer.yaml": ANSWER})
    work = {f"{A}/q=detail/question.yaml": QUESTION}
    work |= {f"{A}/{name}": content for name, content in FINDING.items()}
    script(step(work), step({f"{A}/verdict.yaml": ACCEPTED}, events=acceptor()))
    ran = [drive(capsys)[1][0].get("ran") for _ in range(2)]
    assert ran == ["work", "propose"]
    assert status(capsys)[A] == "decomposed"
    assert not (tmp_path / A / "finding.yaml").exists()


def test_an_accepted_verdict_whose_check_fails_on_the_record_is_not_carried(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """`attack_b_ignored_check_input`: a check that passes only with an input git ignores."""
    _ = build(tmp_path, {".gitignore": "__pycache__/\n"})
    _ = tree(tmp_path, PROPOSED)
    left = {
        f"{A}/__pycache__/count": "3\n",
        f"{A}/check": '#!/bin/sh\ntest "$(cat __pycache__/count)" = 3\n',
        f"{A}/result.json": {"count": 3},
        f"{A}/finding.yaml": SUPPORTED,
    }
    script(step(left), step({f"{A}/verdict.yaml": ACCEPTED}, events=acceptor()))
    turns = [drive(capsys) for _ in range(2)]
    assert turns[1][0] == 1
    assert turns[1][1][1] == {"stop": "check", "exit": 1}
    assert status(capsys)[A] == "worked"
    assert not (tmp_path / A / "verdict.yaml").exists()
    record = record_of(capsys, "accept")
    assert record["check-rerun-exit"] == 1
    assert record["dropped"] == [{"path": f"{A}/verdict.yaml", "reason": "check"}]
    assert committed(tmp_path)[:2] == ["questions: accept q=x/a=y", "questions: work q=x/a=y"]


@pytest.mark.parametrize("bound", ["MAX_ADDED_FILES", "MAX_ADDED_BYTES"])
def test_a_run_that_adds_more_than_its_bound_has_nothing_read_or_carried(
    tmp_path: Path,
    put: Put,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
    bound: str,
):
    monkeypatch.setattr(drive_module, bound, 3)
    _ = tree(tmp_path)
    finding = {f"{A}/{n}": c for n, c in FINDING.items()}
    script(step({**finding, **({f"{A}/x.py": "1\n"} if bound == "MAX_ADDED_FILES" else {})}))
    assert drive(capsys)[0] == 0
    dropped = record_of(capsys, "work")["dropped"]
    assert {d["reason"] for d in dropped} == {"too-large"}, dropped  # pyright: ignore
    assert len(dropped) == len(finding) + (bound == "MAX_ADDED_FILES")  # pyright: ignore
    assert not (tmp_path / A / "finding.yaml").exists()
