"""The box a run gets (`drive.box`): its view of the record, its givens' objects, its transcripts."""

import json
import os
import re
import shutil
import subprocess
from collections.abc import Mapping
from pathlib import Path

import pytest
from ratchet import cli, drive as drive_module, git as ratchet_git
from ratchet.tree import File, Files

from .ratchet_trees import ANSWER, QUESTION, build, commit_all, git, judged, render, run
from .test_drive import (
    BLOCK,
    COLON,
    LIMIT,
    NOTES,
    PROPOSED,
    Put,
    drive,
    log,
    resume,
    script,
    started_in,
    step,
    tree,
)
from .test_drive import put as put  # the fixture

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
# What a run on `q=x/a=y` of `PROPOSED` is not lent.
SIBLINGS = {
    "CLAUDE.md": "How runs work.\n",
    "q=x/a=z/answer.yaml": ANSWER,
    "q=u/question.yaml": QUESTION,
    **judged("q=u/a=v"),
}
GIVEN_ANSWERS = [
    *("q=t/a=s/answer.yaml", "q=w/a=v/answer.yaml", "q=w/a=v/check"),
    *("q=w/a=v/finding.yaml", "q=w/a=v/result.json", "q=w/a=v/verdict.yaml"),
]


def files(spec: Mapping[str, object]) -> Files:
    return {name: File(render(name, content).encode()) for name, content in spec.items()}


def test_a_run_on_an_answer_sees_it_the_question_beside_it_and_its_given_answers_only():
    seen = drive_module.view(files(RECORD), "q=x/a=y", "questions")
    assert sorted(seen) == sorted(
        ["CLAUDE.md", "q=x/question.yaml", "q=x/a=y/answer.yaml", *GIVEN_ANSWERS]
    )


def test_a_run_on_a_question_sees_it_whole_but_its_run_records():
    seen = drive_module.view(files(RECORD), "q=x", "questions")
    assert sorted(seen) == sorted(
        ["CLAUDE.md", "q=x/question.yaml", "q=x/a=y/answer.yaml", "q=x/a=z/answer.yaml"]
        + GIVEN_ANSWERS
    )


def test_the_boxs_git_directory_holds_its_file_givens_and_nothing_else(tmp_path: Path):
    repo = tmp_path / "repo"
    first = commit_all(build(repo, {"d/given.csv": "3\n", "d/other.csv": "x\n"}), "givens")
    _ = git(repo, "checkout", "--quiet", "-b", "elsewhere")  # HEAD is not the default branch
    _ = commit_all(build(repo, {"d/given.csv": "4\n"}), "later")
    lent = tmp_path / "lent"
    givens = [("d/given.csv", first[:7]), ("d/given.csv", "HEAD"), ("nowhere", first)]
    ratchet_git.lend(repo, lent, givens)

    def show(name: str) -> str | None:
        done = subprocess.run(
            ["git", "--git-dir", str(lent), "show", name], capture_output=True, text=True
        )
        return done.stdout if done.returncode == 0 else None

    assert (show(f"{first}:d/given.csv"), show("HEAD:d/given.csv")) == ("3\n", "4\n")
    assert show(f"{first}:d/other.csv") is None
    listed = git(lent, "cat-file", "--batch-check", "--batch-all-objects").splitlines()
    assert len(listed) == 8  # per given: a commit, two trees, a blob


SEES = """\
cd "$STANDIN_LOG/.."
find questions -type f | sort > "$STANDIN_LOG/seen"
git show {commit}:d/given.csv > "$STANDIN_LOG/given"
git show {commit}:d/other.csv > "$STANDIN_LOG/other" 2>&1 || echo refused > "$STANDIN_LOG/other"
echo '{events}'
"""


def test_a_scripted_run_sees_its_view_and_its_given_file_only(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    commit = commit_all(build(tmp_path, {"d/given.csv": "3\n", "d/other.csv": "x\n"}), "givens")
    given = {"path": "d/given.csv", "commit": commit}
    answer = {**ANSWER, "givens": [given]}
    _ = tree(tmp_path, {**PROPOSED, **SIBLINGS, "q=x/a=y/answer.yaml": answer})
    events = json.dumps([{"type": "system"}, {"type": "result", "session_id": "s-1"}])
    put("claude", SEES.format(commit=commit, events=events))
    code, lines = drive(capsys)
    assert (code, lines[0]["path"]) == (0, "questions/q=x/a=y")
    seen = (log() / "seen").read_text().splitlines()
    assert seen == [
        f"questions/{n}" for n in ["CLAUDE.md", "q=x/a=y/answer.yaml", "q=x/question.yaml"]
    ]
    assert ((log() / "given").read_text(), (log() / "other").read_text()) == ("3\n", "refused\n")


def test_a_run_and_its_resume_share_a_transcript_store_and_no_other_turn_does(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: COLON}), resume({NOTES: BLOCK}), step())
    assert [drive(capsys)[0], drive(capsys)[0]] == [0, 0]
    runs = [(log() / f"boxed.{n}.run").read_text().strip() for n in (1, 2, 3)]
    assert runs[0] and runs[0] == runs[1] != runs[2]
    assert started_in(1) == started_in(2) == tmp_path.resolve() / "questions/q=x/a=y"


def test_checks_rerun_each_check_boxed_on_a_throwaway_copy_of_its_view(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    check = "#!/bin/sh\ntouch made\ntest -e answer.yaml && test ! -e ../a=y/answer.yaml\n"
    _ = tree(tmp_path, {**RECORD, **judged("q=x/a=z"), "q=x/a=z/check": check})
    code = cli.main(["--root", "questions", "checks"])
    lines = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert (code, [(line["path"], line["exit"]) for line in lines]) == (
        0,
        [("questions/q=w/a=v", 0), ("questions/q=x/a=z", 0)],
    )
    assert not (tmp_path / "questions/q=x/a=z/made").exists()
    assert (log() / "boxed.2.argv").read_text().splitlines()[3:5] == ["sh", "-c"]


def test_the_real_box_keeps_a_runs_transcripts_for_its_resume_alone(tmp_path: Path):
    if not (shutil.which("bwrap") and shutil.which("claude")):
        pytest.skip("no bwrap or claude here")
    repo = tmp_path / "repo"
    root = build(repo / "questions", PROPOSED)
    _ = commit_all(repo, "tree")
    transcripts = tmp_path / "transcripts"
    store = "$HOME/.claude/projects"

    def boxed(run: str, script: str) -> str:
        done = subprocess.run(
            [str(drive_module.BOXED), str(root), str(root / "q=x/a=y"), "--", "bash", "-c", script],
            cwd=repo,
            env={**os.environ, "BOXED_TRANSCRIPTS": str(transcripts), "BOXED_RUN": run},
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
        )
        if done.returncode != 0 and done.stderr.startswith("boxed:"):
            pytest.skip(done.stderr.strip())
        assert done.returncode == 0, done.stderr
        return done.stdout

    _ = boxed("r1", f"echo kept > {store}/s.jsonl")
    assert (boxed("r1", f"cat {store}/s.jsonl"), boxed("r2", f"ls {store}")) == ("kept\n", "")
    kept = [p.relative_to(transcripts) for p in transcripts.rglob("*") if p.is_file()]
    assert kept == [Path(re.sub("[^A-Za-z0-9]", "-", str(root.resolve())), "r1", "s.jsonl")]
