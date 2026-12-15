from collections.abc import Mapping
from pathlib import Path

import pytest
from ratchet import lint, tree
from .ratchet_trees import (
    ACCEPTED,
    ANSWER,
    QUESTION,
    build,
    commit_all,
    holding,
    judged,
    run,
    worked,
)

HOLDING = holding("q=x/a=y")
LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}


def rules(tmp_path: Path, files: Mapping[str, object], repo: Path | None = None) -> set[str]:
    root = tree.load(build(tmp_path / "questions", files))
    return {problem["rule"] for problem in lint.lint(root, repo)}


def without(files: Mapping[str, object], name: str) -> Mapping[str, object]:
    return {path: content for path, content in files.items() if path != name}


def test_a_tree_using_every_record_and_given_passes(tmp_path: Path):
    commit = commit_all(build(tmp_path, {"README": "given\n"}), "a file to give")
    givens = [
        {"path": "README", "commit": commit},
        {"answer": "questions/q=w/a=v"},
        {"ruling": "Use the count.", "by": "owner", "at": "2026-12-13"},
    ]
    files = {
        **HOLDING,
        **holding("q=w/a=v"),
        "q=x/question.yaml": {**QUESTION, "givens": givens, "budget-minutes": 20},
        "q=x/need.yaml": {"needed": True, "by": "owner", "words": "yes", "at": "2026-12-13"},
        "q=x/notes.yaml": ["noticed"],
        "q=x/run.propose.1.yaml": run("propose", "proposer"),
        "q=x/run.propose.2.yaml": run("propose", "proposer", dollars=0.25),
        "q=x/a=y/answer.yaml": {**ANSWER, "givens": givens},
        "spend-limit.yaml": [
            {"tokens": 1, "by": "agent", "at": "2026-12-13", "ground": "g"},
            {"dollars": 2.5, "by": "owner", "at": "2026-12-13", "ground": "g"},
        ],
    }
    assert rules(tmp_path, files, tmp_path) == set()


def test_an_answer_directory_admits_the_code_beside_its_check(tmp_path: Path):
    files = {
        **HOLDING,
        "q=x/a=y/result.json": {},
        "q=x/a=y/check": "#!/bin/sh\npython3 measure.py\n",
        "q=x/a=y/measure.py": "print(1)\n",
        "q=x/a=y/table.py": "print(2)\n",
    }
    assert "record" not in rules(tmp_path, files)


@pytest.mark.parametrize(
    "files",
    [
        pytest.param({**HOLDING, "q=x/question.yaml": {"question": "?"}}, id="invalid"),
        pytest.param(
            {**HOLDING, "q=x/a=y/run.propose.1.yaml": run("propose", "p")}, id="role-at-a"
        ),
        pytest.param(without(HOLDING, "q=x/question.yaml"), id="no-question"),
        pytest.param({**HOLDING, "q=x/notes.yaml": "[unclosed\n"}, id="unparseable"),
        pytest.param({**HOLDING, "q=x/run.work.1.yaml": run("work", "w")}, id="role-at-q"),
        pytest.param({**HOLDING, "q=x/a=y/run.work.2.yaml": run("accept", "w")}, id="role-name"),
        pytest.param({**HOLDING, "spend-limit.yaml": [{"tokens": 1}]}, id="spend-limit"),
        pytest.param(
            {**HOLDING, "spend-limit.yaml": [{**LIMIT, "tokens": 1, "dollars": 1}]}, id="both-units"
        ),
    ],
)
def test_every_record_is_known_and_valid(tmp_path: Path, files: Mapping[str, object]):
    assert rules(tmp_path, files) == {"record"}


def test_files_and_directories_that_are_not_records_are_not_ratchets(tmp_path: Path):
    files = {
        **HOLDING,
        "q=x/draft.md": "thinking\n",
        "q=x/a=y/cache/f.json": {},
        "q=x/scratch/notes.yaml": "[unclosed\n",
        "scratch/f": "\n",
    }
    assert rules(tmp_path, files) == set()


@pytest.mark.parametrize(
    "files",
    [
        pytest.param({**HOLDING, "a=z/answer.yaml": ANSWER}, id="answer-at-root"),
        pytest.param({**HOLDING, "q=x/a=y/a=z/answer.yaml": ANSWER}, id="answer-in-answer"),
        pytest.param({**HOLDING, "q=x/q=z/question.yaml": QUESTION}, id="question-in-question"),
    ],
)
def test_q_and_a_alternate_beneath_the_root(tmp_path: Path, files: Mapping[str, object]):
    assert rules(tmp_path, files) == {"shape"}


@pytest.mark.parametrize(
    "files",
    [
        pytest.param(without(HOLDING, "q=x/a=y/check"), id="no-check"),
        pytest.param(without(HOLDING, "q=x/a=y/result.json"), id="no-result"),
    ],
)
def test_a_finding_has_a_check_and_a_result(tmp_path: Path, files: Mapping[str, object]):
    assert rules(tmp_path, files) == {"finding-evidence"}


def test_a_check_is_executable(tmp_path: Path):
    (build(tmp_path / "questions", HOLDING) / "q=x/a=y/check").chmod(0o644)
    assert rules(tmp_path, {}) == {"finding-evidence"}


def test_an_underdefined_question_is_answered_only_through_sub_questions(tmp_path: Path):
    underdefined = {"q=x/question.yaml": {**QUESTION, "result-form": None}}
    assert rules(tmp_path / "1", {**HOLDING, **underdefined, **holding("q=x/a=y/q=z/a=v")}) == set()
    assert rules(tmp_path / "2", {**HOLDING, **underdefined}) == {"underdefined"}


@pytest.mark.parametrize(
    "files",
    [
        pytest.param(without(HOLDING, "q=x/a=y/run.work.1.yaml"), id="no-work-run"),
        pytest.param(without(HOLDING, "q=x/a=y/run.accept.1.yaml"), id="no-accept-run"),
        pytest.param({**HOLDING, "q=x/a=y/run.accept.2.yaml": run("accept", "worker")}, id="same"),
    ],
)
def test_a_verdict_follows_a_work_run_and_a_separate_accept_run(
    tmp_path: Path, files: Mapping[str, object]
):
    assert rules(tmp_path, files) == {"verdict-runs"}


def test_a_verdict_follows_a_finding(tmp_path: Path):
    files = {
        "q=x/question.yaml": QUESTION,
        "q=x/a=y/answer.yaml": ANSWER,
        "q=x/a=y/verdict.yaml": judged("q=x/a=y")["q=x/a=y/verdict.yaml"],
        "q=x/a=y/run.work.1.yaml": run("work", "worker"),
        "q=x/a=y/run.accept.1.yaml": run("accept", "acceptor"),
    }
    assert rules(tmp_path, files) == {"verdict-runs"}


@pytest.mark.parametrize(
    "given",
    [
        pytest.param({"path": "README", "commit": "0123456789abcdef"}, id="no-such-commit"),
        pytest.param({"path": "MISSING", "commit": "COMMIT"}, id="no-such-path"),
        pytest.param({"answer": "questions/q=w/a=v"}, id="answer-not-holding"),
        pytest.param({"answer": "questions/q=nowhere/a=v"}, id="answer-missing"),
    ],
)
def test_a_given_resolves(tmp_path: Path, given: Mapping[str, object]):
    commit = commit_all(build(tmp_path, {"README": "given\n"}), "a file to give")
    given = {k: commit if v == "COMMIT" else v for k, v in given.items()}
    files = {
        **HOLDING,
        "q=x/a=y/answer.yaml": {**ANSWER, "givens": [given]},
        "q=w/question.yaml": QUESTION,
        **worked("q=w/a=v"),
    }
    assert rules(tmp_path, files, tmp_path) == {"givens"}


def test_a_given_commit_is_a_hex_object_id_never_a_ref(tmp_path: Path):
    commit = commit_all(build(tmp_path, {"README": "given\n"}), "a file to give")
    for n, ref in enumerate(["HEAD", "main", "HEAD~1", commit[:6], commit.upper()]):
        given = {"path": "README", "commit": ref}
        files = {**HOLDING, "q=x/a=y/answer.yaml": {**ANSWER, "givens": [given]}}
        assert "record" in rules(tmp_path / str(n), files, tmp_path), ref
    for n, ok in enumerate([commit, commit[:7]]):
        given = {"path": "README", "commit": ok}
        files = {**HOLDING, "q=x/a=y/answer.yaml": {**ANSWER, "givens": [given]}}
        assert rules(tmp_path / f"ok{n}", files, tmp_path) == set(), ok


def test_a_verdict_accepted_has_check_exit_zero(tmp_path: Path):
    def verdict(kind: str, exit: int | None) -> Mapping[str, object]:
        return judged("q=x/a=y", verdict={**ACCEPTED, "verdict": kind, "check-exit": exit})

    files = {"q=x/question.yaml": QUESTION}
    for n, exit in enumerate([1, None]):
        assert rules(tmp_path / str(n), {**files, **verdict("accepted", exit)}) == {"record"}
    assert rules(tmp_path / "ok", {**files, **verdict("accepted", 0)}) == set()
    for n, exit in enumerate([1, None]):
        assert rules(tmp_path / f"b{n}", {**files, **verdict("broken", exit)}) == set()


def test_what_git_ignores_is_not_in_the_tree(tmp_path: Path):
    ignored = {
        ".gitignore": "/questions/q=x/notes.yaml\n",
        "questions/q=x/notes.yaml": "[unclosed\n",
    }
    _ = commit_all(build(tmp_path, {"README": "\n"}), "a repository")
    _ = build(tmp_path, ignored)
    assert rules(tmp_path, HOLDING, tmp_path) == set()
    assert rules(tmp_path, {"q=x/a=y/notes.yaml": "[unclosed\n"}, tmp_path) == {"record"}
