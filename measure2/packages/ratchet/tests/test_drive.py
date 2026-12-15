"""`ratchet drive`, end to end: real git, real lint, real commits, with a scripted `claude`.

PATH holds only the stand-in and the system's own directories, so no test can
reach a real `claude`; and `drive.BOXED` is a stand-in box that logs its
arguments and runs its command unboxed, so the stand-in may write where a boxed
run could not. The stand-in plays a script of launches: each call of
`claude`, a run or a resume, takes the next step, leaves its files and prints
its events. A tree's repository borrows this one's objects (`commit_all`), so a
given pinned to a commit of this repository resolves in it.
"""

import json
import os
import shutil
import subprocess
import sys
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

import pytest
from ratchet import cli, drive as drive_module
from .ratchet_trees import ANSWER, QUESTION, build, commit_all, git, render

type Put = Callable[[str, str], None]

LIMIT = {"by": "owner", "at": "2026-12-13", "ground": "g"}
PROPOSED = {
    "spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}],
    "q=x/question.yaml": QUESTION,
    "q=x/a=y/answer.yaml": ANSWER,
}
USAGE = {"input_tokens": 2, "output_tokens": 30, "cache_read_input_tokens": 400}
RESULT = {
    "type": "result",
    "session_id": "s-1",
    "is_error": False,
    "permission_denials": [],
    "total_cost_usd": 0.25,
    "usage": {**USAGE, "cache_creation_input_tokens": 1000},
}
LAUNCHED = [{"type": "system", "subtype": "init", "session_id": "s-1"}]
RESUMED = {**RESULT, "total_cost_usd": 0.5, "usage": {"input_tokens": 1}}

STANDIN = """\
import json, shutil, sys
from pathlib import Path

calls = Path("claude.calls")
n = int(calls.read_text()) + 1 if calls.exists() else 1
calls.write_text(str(n))
Path(f"claude.{n}.argv").write_text("".join(arg + "\\n" for arg in sys.argv[1:]))
steps = json.loads(Path("claude.script.json").read_text())
if n > len(steps):
    sys.exit(1)
for name, body in steps[n - 1]["files"].items():
    path = Path(name)
    if body is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
        if path.name == "check":
            path.chmod(0o755)
    elif path.is_dir():
        shutil.rmtree(path)
    else:
        path.unlink()
print(json.dumps(steps[n - 1]["events"]))
sys.exit(steps[n - 1]["status"])
"""


def step(
    files: Mapping[str, object | None] | None = None,
    events: Sequence[object] = (*LAUNCHED, RESULT),
    status: int = 0,
) -> Mapping[str, object]:
    """One call of `claude`: the files it leaves (None deletes one), its events, its exit status.

    Paths are from the test's directory; files are written as `build` writes them.
    """
    rendered = {n: None if c is None else render(n, c) for n, c in (files or {}).items()}
    return {"files": rendered, "events": list(events), "status": status}


def resume(
    files: Mapping[str, object | None] | None = None, status: int = 0
) -> Mapping[str, object]:
    """A resume's step: as `step`, with the result event a resume prints."""
    return step(files, [RESUMED], status)


def script(*steps: Mapping[str, object]) -> None:
    """What the next calls of `claude` do, in order. A call past the last exits 1, printing nothing.

    Call `n` logs its arguments to `claude.n.argv`.
    """
    _ = Path("claude.script.json").write_text(json.dumps(steps))


def argv(n: int, program: str = "claude") -> list[str] | None:
    """The arguments of the `n`th call of `program`, or None if there was none."""
    path = Path(f"{program}.{n}.argv")
    return path.read_text().splitlines() if path.exists() else None


BOXED = """\
n=1; while [ -e "boxed.$n.argv" ]; do n=$((n + 1)); done
printf '%s\\n' "$@" > "boxed.$n.argv"
shift 3
exec "$@"
"""


@pytest.fixture
def put(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Put:
    """Install `put(name, body)`: a stand-in program `name` running the shell `body`.

    `claude` is the scripted stand-in, scripted to one clean launch that leaves nothing;
    `boxed` the stand-in box, logging call `n`'s arguments to `boxed.n.argv`.
    """
    bin = tmp_path / "bin"
    bin.mkdir()
    monkeypatch.setenv("PATH", f"{bin}:/usr/bin:/bin")
    monkeypatch.chdir(tmp_path)

    def put(name: str, body: str, shebang: str = "/bin/sh") -> None:
        path = bin / name
        _ = path.write_text(f"#!{shebang}\n{body}\n")
        path.chmod(0o755)

    put("claude", STANDIN, sys.executable)
    put("boxed", BOXED)
    monkeypatch.setattr(drive_module, "BOXED", bin / "boxed")
    script(step())
    assert shutil.which("claude") == str(bin / "claude")
    return put


def tree(tmp_path: Path, files: Mapping[str, object] = PROPOSED) -> Path:
    root = build(tmp_path / "questions", files)
    _ = commit_all(tmp_path, "tree")
    return root


def drive(capsys: pytest.CaptureFixture[str], *argv: str) -> tuple[int, list[dict[str, object]]]:
    code = cli.main(["drive", *argv])
    return code, [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def cli_lines(
    capsys: pytest.CaptureFixture[str], *argv: str
) -> tuple[int, list[dict[str, object]]]:
    code = cli.main(["--root", "questions", *argv])
    return code, [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def stops(lines: Sequence[Mapping[str, object]]) -> list[object]:
    return [line.get("stop") for line in lines]


def paths(problems: object) -> list[object]:
    """The `path` of each problem in a list of them, as a stop line or run record holds it."""
    assert isinstance(problems, list)
    return [p["path"] for p in problems]  # pyright: ignore[reportUnknownVariableType]


def committed(tmp_path: Path) -> list[str]:
    return git(tmp_path, "log", "--format=%s").splitlines()


def clean(tmp_path: Path) -> bool:
    return git(tmp_path, "status", "--porcelain", "--", "questions") == ""


def test_a_turn_launches_records_billed_totals_and_commits(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    code, lines = drive(capsys)
    record = "questions/q=x/a=y/run.work.1.yaml"
    assert (code, len(lines)) == (0, 1)
    assert {**lines[0], "minutes": "-"} == {
        **{"ran": "work", "path": "questions/q=x/a=y", "record": record, "agent": "s-1"},
        **{"minutes": "-", "tokens": 1432, "dollars": 0.25},
    }
    assert argv(1) == [
        *("--dangerously-skip-permissions", "--verbose"),
        *("-p", "--agent", "task-work", "--output-format", "json"),
        "Your directory: questions/q=x/a=y",
    ]
    assert committed(tmp_path) == ["questions: work q=x/a=y", "tree"]
    assert clean(tmp_path)
    _, lines = cli_lines(capsys, "runs")
    assert lines[-1]["billed"] == {
        **{"input-tokens": 2, "output-tokens": 30, "cache-read-input-tokens": 400},
        **{"cache-creation-input-tokens": 1000, "dollars": 0.25},
    }


def test_a_turn_runs_no_tripwire(tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]):
    """The register's `ratchet checks` ran every answer's check, which may write (a `cache/`)."""
    _ = tree(tmp_path)
    put("tripwires", "mkdir questions/q=x/a=y/cache; exit 1")
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert not (tmp_path / "questions/q=x/a=y/cache").exists()


def test_the_commit_subject_names_the_tree(tmp_path: Path, put: Put):
    _ = build(tmp_path / "trials", PROPOSED)
    _ = commit_all(tmp_path, "tree")
    assert cli.main(["--root", "trials", "drive"]) == 0
    assert committed(tmp_path)[0] == "trials: work q=x/a=y"


def test_a_spent_limit_stops_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "spend-limit.yaml": [{**LIMIT, "dollars": 0}]})
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, ["limit"])
    assert lines[0]["unit"] == "dollars"
    assert argv(1) is None


def test_since_is_rejected(tmp_path: Path, put: Put):
    _ = tree(tmp_path)
    with pytest.raises(SystemExit):
        _ = cli.main(["drive", "--since", "2026-12-13T00:00:00+00:00"])
    assert argv(1) is None


def test_nothing_ready_stops(tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]):
    _ = tree(tmp_path, {"spend-limit.yaml": PROPOSED["spend-limit.yaml"]})
    assert drive(capsys) == (1, [{"stop": "nothing-ready"}])


def test_a_launch_that_never_started_stops_and_records_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(events=[], status=1))
    code, lines = drive(capsys)
    assert (code, [(line["stop"], line["recorded"]) for line in lines]) == (1, [("launch", False)])
    assert committed(tmp_path) == ["tree"]


@pytest.mark.parametrize(
    ("result", "status"),
    [
        pytest.param({**RESULT, "is_error": True}, 0, id="is-error"),
        pytest.param(RESULT, 1, id="exit"),
    ],
)
def test_a_failed_run_is_still_recorded_and_committed_then_stops(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], result: object, status: int
):
    _ = tree(tmp_path)
    script(step(events=[*LAUNCHED, result], status=status))
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "run-failed"])
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"


def test_a_run_with_a_permission_denial_and_clean_records_goes_on(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(events=[*LAUNCHED, {**RESULT, "permission_denials": [{"tool_name": "Bash"}]}]))
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"


# Round 1, turn 10: prose holding `: ` unquoted, which YAML reads as a mapping.
NOTES = "questions/q=x/a=y/notes.yaml"
COLON = "- Observation: the count is 3, as claimed.\n"
BLOCK = "- |\n  Observation: the count is 3, as claimed.\n"


def test_an_unquoted_colon_the_resume_fixes_goes_on_as_a_clean_turn(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: COLON}), resume({NOTES: BLOCK}))
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert (lines[0]["tokens"], lines[0]["dollars"]) == (1433, 0.75)
    resumed = argv(2)
    assert resumed is not None
    assert resumed[2:7] == ["-p", "--resume", "s-1", "--output-format", "json"]
    assert NOTES in "\n".join(resumed[7:])
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    assert clean(tmp_path)
    _, lines = cli_lines(capsys, "runs")
    assert (lines[-1]["resumed"], lines[-1]["tokens"]) == (True, 1433)
    assert lines[-1]["billed"]["dollars"] == 0.75  # pyright: ignore[reportIndexIssue]
    assert paths(lines[-1]["resumed-for"]) == [NOTES]


def test_every_launch_a_run_and_its_resume_goes_through_the_box_on_its_directory(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    root = tree(tmp_path).resolve()
    script(step({NOTES: COLON}), resume({NOTES: BLOCK}))
    code, _ = drive(capsys)
    assert code == 0
    for n in (1, 2):
        box = [str(root), str(root / "q=x/a=y"), "--"]
        assert argv(n, "boxed") == [*box, "claude", *(argv(n) or ["never called"])]
    assert (argv(3), argv(3, "boxed")) == (None, None)


def test_permissions_are_skipped_in_one_place_only_and_it_launches_in_the_real_box():
    """With `test_every_launch_...`: no launch of `claude` that skips permissions is unboxed."""
    flag = "--dangerously-skip-permissions"
    src = Path(drive_module.__file__).parent
    found = {p.name: p.read_text().count(f'"{flag}"') for p in src.rglob("*.py")}
    assert {name: n for name, n in found.items() if n} == {"drive.py": 1}
    root, directory = Path("/r"), Path("/r/q=x")
    assert drive_module.launch(root, directory, "-p")[:6] == [
        *(str(drive_module.BOXED), "/r", "/r/q=x", "--", "claude", flag)
    ]
    assert drive_module.BOXED == Path(__file__).parents[3] / "bin/boxed"
    assert os.access(drive_module.BOXED, os.X_OK)


def test_a_lint_error_the_resume_leaves_stops_uncommitted(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: COLON}), resume())
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"])
    assert paths(lines[1]["own"]) == [NOTES]
    assert committed(tmp_path) == ["tree"]
    _, lines = cli_lines(capsys, "runs")
    assert lines[-1]["resumed"] is True


def test_a_failed_resume_stops_on_lint_even_if_the_tree_is_clean(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: COLON}), resume({NOTES: None}, status=1))
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"])
    assert (lines[1]["own"], lines[1]["elsewhere"]) == ([], [])
    assert lines[1]["resume-failed"]["exit"] == 1  # pyright: ignore[reportIndexIssue]
    assert committed(tmp_path) == ["tree"]


def test_a_stray_pycache_git_ignores_is_neither_resumed_for_nor_committed(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = build(tmp_path, {".gitignore": "__pycache__/\n"})
    _ = tree(tmp_path)
    script(step({"questions/q=x/a=y/__pycache__/derive.cpython-314.pyc": "\0"}))
    code, _ = drive(capsys)
    assert (code, argv(2)) == (0, None)
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    assert "__pycache__" not in git(tmp_path, "ls-files", "--", "questions")


def test_a_directory_a_run_leaves_beside_its_records_is_committed_with_them(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({"questions/q=x/a=y/cache/f": ""}))
    code, lines = drive(capsys)
    assert (code, len(lines), argv(2)) == (0, 1, None)
    assert clean(tmp_path)


ELSEWHERE = "questions/q=x/notes.yaml"


def test_a_lint_error_outside_the_runs_directory_stops_without_a_resume(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({ELSEWHERE: "[unclosed\n"}))
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"])
    assert lines[1]["own"] == []
    assert paths(lines[1]["elsewhere"]) == [ELSEWHERE]
    assert argv(2) is None
    assert committed(tmp_path) == ["tree"]


def test_a_tree_that_fails_lint_stops_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "q=x/notes.yaml": "[unclosed\n"})
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, ["lint"])
    assert paths(lines[0]["elsewhere"]) == [ELSEWHERE]
    assert argv(1) is None


def test_records_an_earlier_turn_left_are_committed_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = build(tree(tmp_path), {"q=x/notes.yaml": ["noticed"]})
    code, _ = drive(capsys)
    assert code == 0
    assert committed(tmp_path) == [
        "questions: work q=x/a=y",
        "questions: commit what an earlier turn left",
        "tree",
    ]
    assert clean(tmp_path)


# A file of this repository, at a commit of it: resolves only by the borrowed objects.
GIVEN = {"path": "measure2/trials/meter-log.csv", "commit": "f072b66a"}
WORKED = {
    "q=x/a=y/finding.yaml": {"finding": "supported", "summary": "The sum is 4620.7."},
    "q=x/a=y/result.json": {"litres": 4620.7},
    "q=x/a=y/check": "#!/bin/sh\nexit 0\n",
}


def test_a_lint_stop_then_a_clean_turn_commits_what_the_stopped_turn_left(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """Round 2, turn 8: the records a turn stopped on `lint` left go in with the next clean turn."""
    _ = tree(tmp_path, {**PROPOSED, "q=x/question.yaml": {**QUESTION, "givens": [GIVEN]}})
    left = {f"questions/{name}": content for name, content in WORKED.items()}
    script(step({**left, NOTES: COLON}), resume(), step())
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"])
    assert paths(lines[1]["own"]) == [NOTES]
    assert committed(tmp_path) == ["tree"]
    _ = build(tmp_path, {NOTES: BLOCK})
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "accept")
    assert committed(tmp_path)[:2] == [
        "questions: accept q=x/a=y",
        "questions: commit what an earlier turn left",
    ]
    left_behind = git(tmp_path, "show", "--name-only", "--format=", "HEAD~1").splitlines()
    assert "questions/q=x/a=y/run.work.1.yaml" in left_behind
    assert "questions/q=x/a=y/finding.yaml" in left_behind
    assert NOTES in left_behind
    assert clean(tmp_path)


JQ = shutil.which("jq")  # found on the PATH pytest started with, before `put` narrows it


def need_register() -> str:
    """The tripwire register's row on questions without a judgment of need, as `questions/` has it."""
    rows = (Path(__file__).parents[3] / "questions/tripwires.yaml").read_text().split("\n- ")
    (row,) = [r for r in rows if r.startswith("simplification: the owner answers every question")]
    return "- " + row.strip() + "\n"


def test_sub_questions_a_work_run_poses_are_offered_and_the_need_tripwire_fires_on_them(
    tmp_path: Path,
    put: Put,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
):
    assert JQ, "the register's row needs jq"
    os.symlink(JQ, tmp_path / "bin/jq")
    monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}:{Path(sys.executable).parent}:/usr/bin:/bin")
    need = {"needed": True, "by": "owner", "words": "yes", "at": "2026-12-13"}
    _ = tree(tmp_path, {**PROPOSED, "tripwires.yaml": need_register(), "q=x/need.yaml": need})
    subs = [f"q=x/a=y/q=part-{n}" for n in range(1, 5)]
    script(step({f"questions/{sub}/question.yaml": QUESTION for sub in subs}))
    code, lines = drive(capsys)
    assert (code, len(lines)) == (0, 1)
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    wires = subprocess.run(
        ["tripwires", "questions/tripwires.yaml"], capture_output=True, text=True
    )
    assert wires.returncode == 1
    assert "the owner answers every question" in wires.stdout
    _, lines = cli_lines(capsys, "next")
    assert [(line["action"], line["path"]) for line in lines] == [
        ("propose", f"questions/{sub}") for sub in subs
    ]
