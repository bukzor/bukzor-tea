"""`ratchet drive`, end to end: real git, real lint, real commits, with a scripted `claude`.

PATH holds only the stand-in and the system's own directories, so no test can
reach a real `claude`; and `launch.worker.BOXED` is a stand-in box that logs its
arguments and binds what the real box lends: the copy of the run's view that
`drive` names, at the tree's path, read-only but for the run's own directory;
and the git directory of its givens as the repository's `.git`. So a run sees
and writes its view and never the working tree. The rest of the host is
there too, read-only, but for the stand-in's own bookkeeping directory
(`STANDIN_LOG`), where both stand-ins log their calls. The stand-in plays a
script of launches: each call of `claude`, a run or a resume, takes the next
step, leaves its files (paths from the test's directory; a write the box
refuses is skipped, as a real run would go on past it) and prints its events. A tree's repository borrows this
one's objects (`commit_all`), so a given pinned to a commit of this repository
resolves in it.
"""

import json
import os
import shutil
import subprocess
import sys
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from unittest.mock import ANY

import pytest
from drive import cli, drive as drive_module
from launch import bounds, worker
from record.derive import DEFAULT_BUDGET_MINUTES
from record_trees import ANSWER, QUESTION, build, commit_all, git, render, run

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
import json, os, re, shutil, sys, time
from pathlib import Path

log = Path(os.environ["STANDIN_LOG"])
calls = log / "claude.calls"
n = int(calls.read_text()) + 1 if calls.exists() else 1
calls.write_text(str(n))
(log / f"claude.{n}.argv").write_text("".join(arg + "\\n" for arg in sys.argv[1:]))
steps = json.loads((log / "claude.script.json").read_text())
if n > len(steps):
    sys.exit(1)
def leave(path, body):
    if body is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
        if path.name == "check":
            path.chmod(0o755)
    elif path.is_dir():
        shutil.rmtree(path)
    else:
        path.unlink()

for name, body in steps[n - 1]["files"].items():
    try:
        leave(log.parent / name, body)
    except OSError:
        pass
if steps[n - 1].get("transcript") is not None:
    # where `bin/boxed` keeps this run's transcripts (the tree is `questions/` here)
    def name(text):
        return re.sub("[^A-Za-z0-9]", "-", text)
    store = Path(os.environ["BOXED_TRANSCRIPTS"]) / name(str(log.parent / "questions"))
    store = store / name(os.environ["BOXED_RUN"]) / name(str(Path.cwd()))  # as ~/.claude/projects
    store.mkdir(parents=True, exist_ok=True)
    with (store / "s-1.jsonl").open("a") as transcript:
        transcript.write(steps[n - 1]["transcript"])
time.sleep(steps[n - 1].get("sleep", 0))
print(json.dumps(steps[n - 1]["events"]))
sys.exit(steps[n - 1]["status"])
"""


def step(
    files: Mapping[str, object | None] | None = None,
    events: Sequence[object] = (*LAUNCHED, RESULT),
    status: int = 0,
    sleep: float = 0,
    transcript: str | None = None,
) -> Mapping[str, object]:
    """One call of `claude`: the files it leaves (None deletes one), its events, its exit status.

    Paths are from the test's directory; files are written as `build` writes them. It writes
    `transcript` into its run's store (as `bin/boxed` keeps it) and sleeps `sleep` seconds
    before it prints.
    """
    rendered = {n: None if c is None else render(n, c) for n, c in (files or {}).items()}
    return {
        "files": rendered,
        "events": list(events),
        "status": status,
        "sleep": sleep,
        "transcript": transcript,
    }


def resume(
    files: Mapping[str, object | None] | None = None, status: int = 0, sleep: float = 0
) -> Mapping[str, object]:
    """A resume's step: as `step`, with the result event a resume prints."""
    return step(files, [RESUMED], status, sleep)


def script(*steps: Mapping[str, object]) -> None:
    """What the next calls of `claude` do, in order. A call past the last exits 1, printing nothing.

    Call `n` logs its arguments to `claude.n.argv`.
    """
    _ = (log() / "claude.script.json").write_text(json.dumps(steps))


def log() -> Path:
    """The stand-ins' bookkeeping directory."""
    return Path(os.environ["STANDIN_LOG"])


def argv(n: int, program: str = "claude") -> list[str] | None:
    """The arguments of the `n`th call of `program`, or None if there was none."""
    path = log() / f"{program}.{n}.argv"
    return path.read_text().splitlines() if path.exists() else None


BWRAP = shutil.which("bwrap")  # found on the PATH pytest started with, before `put` narrows it
BOXED = f"""\
n=1; while [ -e "$STANDIN_LOG/boxed.$n.argv" ]; do n=$((n + 1)); done
printf '%s\\n' "$@" > "$STANDIN_LOG/boxed.$n.argv"
printf '%s\\n' "${{BOXED_RUN:-}}" > "$STANDIN_LOG/boxed.$n.run"
pwd -P > "$STANDIN_LOG/boxed.$n.cwd"
tree=$1 writable=$2; shift 3
dotgit=$(readlink -f "$(git -C "$tree" rev-parse --show-toplevel)/.git")
export GIT_DISCOVERY_ACROSS_FILESYSTEM=1
exec {BWRAP} --ro-bind / / --dev /dev --bind "$STANDIN_LOG" "$STANDIN_LOG" \\
  --ro-bind "$BOXED_COPY" "$tree" --bind "$BOXED_COPY${{writable#"$tree"}}" "$writable" \\
  ${{BOXED_GIT:+--ro-bind "$BOXED_GIT" "$dotgit"}} "$@"
"""


@pytest.fixture
def put(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Put:
    """Install `put(name, body)`: a stand-in program `name` running the shell `body`.

    `claude` is the scripted stand-in, scripted to one clean launch that leaves nothing;
    `boxed` the stand-in box, logging call `n`'s arguments to `boxed.n.argv`, the run it
    names to `boxed.n.run` and the directory it starts in to `boxed.n.cwd`, in the
    bookkeeping directory (`log`).
    """
    bin = tmp_path / "bin"
    bin.mkdir()
    (tmp_path / "standin").mkdir()
    monkeypatch.setenv("STANDIN_LOG", str(tmp_path / "standin"))
    monkeypatch.setenv("BOXED_TRANSCRIPTS", str(tmp_path / "standin" / "transcripts"))
    monkeypatch.setattr(worker, "CLAUDE_TOKENS", None)
    monkeypatch.setattr(worker, "CLAUDE_TOKENS_COST", None)
    monkeypatch.setenv("PATH", f"{bin}:/usr/bin:/bin")
    monkeypatch.chdir(tmp_path)

    def put(name: str, body: str, shebang: str = "/bin/sh") -> None:
        path = bin / name
        _ = path.write_text(f"#!{shebang}\n{body}\n")
        path.chmod(0o755)

    put("claude", STANDIN, sys.executable)
    put("boxed", BOXED)
    monkeypatch.setattr(worker, "BOXED", bin / "boxed")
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
    launched = argv(1)
    assert launched is not None
    assert launched == [
        *("--dangerously-skip-permissions", "--verbose"),
        *("-p", "--agent", "task-work", "--settings", ANY, "--output-format", "json"),
        "Begin.",
    ]
    hook = json.loads(launched[6])["hooks"]["PostToolUse"][0]["hooks"][0]["command"]
    assert "remind.py --started " in hook and hook.endswith(f" --told {DEFAULT_BUDGET_MINUTES:g}")
    assert started_in(1) == tmp_path.resolve() / "questions/q=x/a=y"
    assert committed(tmp_path) == ["questions: work q=x/a=y", "tree"]
    assert clean(tmp_path)
    _, lines = cli_lines(capsys, "runs")
    assert lines[-1]["billed"] == {
        **{"input-tokens": 2, "output-tokens": 30, "cache-read-input-tokens": 400},
        **{"cache-creation-input-tokens": 1000, "dollars": 0.25},
    }


def started_in(n: int) -> Path:
    """The directory the `n`th call of the box started in."""
    return Path((log() / f"boxed.{n}.cwd").read_text().strip())


@pytest.mark.parametrize(
    ("files", "action", "directory"),
    [
        (
            {**PROPOSED, "q=x/question.yaml": {**QUESTION, "result-form": None}},
            "decompose",
            "q=x/a=y",
        ),
        ({**PROPOSED, "q=x/a=y/answer.yaml": None}, "propose", "q=x"),
    ],
)
def test_a_run_starts_its_actions_definition_in_its_directory(
    tmp_path: Path,
    put: Put,
    capsys: pytest.CaptureFixture[str],
    files: Mapping[str, object],
    action: str,
    directory: str,
):
    _ = tree(tmp_path, {n: c for n, c in files.items() if c is not None})
    assert drive(capsys)[0] == 0
    assert (argv(1) or [])[3:5] == ["--agent", f"task-{action}"]
    assert started_in(1) == tmp_path.resolve() / "questions" / directory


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
    assert drive(capsys) == (1, [{"stop": "nothing-ready", "stalled": []}])


def test_a_launch_that_never_started_stops_and_records_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(events=[], status=1))
    code, lines = drive(capsys)
    assert (code, [(line["stop"], line["recorded"]) for line in lines]) == (1, [("launch", False)])
    assert committed(tmp_path) == ["tree"]


@pytest.mark.parametrize(
    ("events", "status"),
    [
        pytest.param([*LAUNCHED, {**RESULT, "is_error": True}], 0, id="is-error"),
        pytest.param([*LAUNCHED, RESULT], 1, id="exit"),
        pytest.param(LAUNCHED, 1, id="no-result"),
    ],
)
def test_a_failed_run_is_recorded_and_committed_and_is_no_stop(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], events: list[object], status: int
):
    _ = tree(tmp_path)
    script(step(events=events, status=status))
    code, lines = drive(capsys)
    assert (code, stops(lines), lines[0]["ran"]) == (0, [None], "work")
    assert lines[0]["run-failed"]["exit"] == status  # pyright: ignore[reportIndexIssue]
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    _, runs = cli_lines(capsys, "runs")
    assert runs[-1]["run-failed"]["exit"] == status  # pyright: ignore[reportIndexIssue]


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
    assert resumed[2:9] == ["-p", "--resume", "s-1", "--settings", ANY, "--output-format", "json"]
    assert NOTES in "\n".join(resumed[9:])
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
    src = Path(__file__).parents[2]  # every package's source
    found = {p.name: p.read_text().count(f'"{flag}"') for p in src.glob("*/src/**/*.py")}
    assert {name: n for name, n in found.items() if n} == {"worker.py": 1}
    root, directory = Path("/r"), Path("/r/q=x")
    assert worker.command(root, directory, "-p")[:6] == [
        *(str(worker.BOXED), "/r", "/r/q=x", "--", "claude", flag)
    ]
    assert worker.BOXED == Path(__file__).parents[3] / "bin/boxed"
    assert os.access(worker.BOXED, os.X_OK)


def dropped(capsys: pytest.CaptureFixture[str]) -> list[tuple[object, object]]:
    """(path, reason) for each file the last committed run record lists as dropped."""
    _, lines = cli_lines(capsys, "runs")
    items = lines[-1].get("dropped", [])
    assert isinstance(items, list)
    return [(d["path"], d["reason"]) for d in items]  # pyright: ignore[reportUnknownVariableType]


def test_a_lint_error_the_resume_leaves_carries_nothing_but_the_record(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: COLON}), resume())
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"])
    assert paths(lines[1]["own"]) == [NOTES]
    assert committed(tmp_path)[:2] == ["questions: work q=x/a=y", "tree"]
    assert not (tmp_path / NOTES).exists()
    assert clean(tmp_path)
    _, lines = cli_lines(capsys, "runs")
    assert lines[-1]["resumed"] is True
    assert dropped(capsys) == [(NOTES, "lint")]


def test_a_failed_resume_stops_on_lint_even_if_the_tree_is_clean(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({NOTES: COLON}), resume({NOTES: None}, status=1))
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"])
    assert (lines[1]["own"], lines[1]["elsewhere"]) == ([], [])
    assert lines[1]["resume-failed"]["exit"] == 1  # pyright: ignore[reportIndexIssue]
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    assert clean(tmp_path)


def test_a_stray_pycache_git_ignores_is_neither_resumed_for_nor_committed(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = build(tmp_path, {".gitignore": "__pycache__/\n"})
    _ = tree(tmp_path)
    pyc = "questions/q=x/a=y/__pycache__/derive.cpython-314.pyc"
    script(step({pyc: "\0"}))
    code, _ = drive(capsys)
    assert (code, argv(2)) == (0, None)
    assert committed(tmp_path)[0] == "questions: work q=x/a=y"
    assert "__pycache__" not in git(tmp_path, "ls-files", "--", "questions")
    assert dropped(capsys) == [(pyc, "ignored")]


def test_the_code_beside_a_finding_is_carried_with_it(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    left = {f"questions/{name}": content for name, content in WORKED.items()}
    script(step({**left, "questions/q=x/a=y/lib/count.py": "print(3)\n"}))
    code, lines = drive(capsys)
    assert (code, len(lines), argv(2)) == (0, 1, None)
    shown = git(tmp_path, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert sorted(shown) == sorted(
        [*left, "questions/q=x/a=y/lib/count.py", str(lines[0]["record"])]
    )
    assert clean(tmp_path)


def test_the_run_record_is_committed_over_an_ignore_rule_and_never_over_a_committed_one(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """A record the working tree lost is still the record's: the next number is taken."""
    answer = tree(tmp_path, {**PROPOSED, "q=x/a=y/run.work.1.yaml": run("work", "w")})
    _ = build(answer, {"q=x/a=y/.gitignore": "run.*\n"})
    _ = commit_all(tmp_path, "ignore run records")
    (answer / "q=x/a=y/run.work.1.yaml").unlink()
    code, lines = drive(capsys)
    assert (code, lines[0]["record"]) == (0, "questions/q=x/a=y/run.work.2.yaml")
    tracked = git(tmp_path, "ls-files", "--", "questions/q=x/a=y").splitlines()
    assert "questions/q=x/a=y/run.work.2.yaml" in tracked


ELSEWHERE = "questions/q=x/notes.yaml"


def test_a_write_outside_the_runs_directory_lands_nowhere(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step({ELSEWHERE: "[unclosed\n"}))
    code, lines = drive(capsys)
    assert (code, len(lines), argv(2)) == (0, 1, None)
    assert not (tmp_path / ELSEWHERE).exists()
    assert clean(tmp_path)


def test_a_tree_that_fails_lint_stops_before_a_launch(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "q=x/notes.yaml": "[unclosed\n"})
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, ["lint"])
    assert paths(lines[0]["elsewhere"]) == [ELSEWHERE]
    assert argv(1) is None


def test_what_the_working_tree_holds_uncommitted_is_neither_read_nor_committed(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """A hand edit reaches `drive` only once it is committed."""
    _ = build(tree(tmp_path), {"q=x/notes.yaml": "[unclosed\n", "q=x/a=y/verdict.yaml": "x"})
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "work")
    assert committed(tmp_path) == ["questions: work q=x/a=y", "tree"]
    untracked = git(tmp_path, "status", "--porcelain", "--", "questions").splitlines()
    assert untracked == ["?? questions/q=x/a=y/verdict.yaml", "?? questions/q=x/notes.yaml"]


WORKED = {
    "q=x/a=y/finding.yaml": {"finding": "supported", "summary": "The sum is 4620.7."},
    "q=x/a=y/result.json": {"litres": 4620.7},
    "q=x/a=y/check": "#!/bin/sh\nexit 0\n",
}


def test_a_lint_stop_carries_nothing_and_the_next_turn_works_the_answer_again(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    """Round 2, turn 8: a turn that stopped on `lint` once left its records for the next."""
    _ = tree(tmp_path)
    left = {f"questions/{name}": content for name, content in WORKED.items()}
    script(step({**left, NOTES: COLON}), resume(), step())
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, [None, "lint"])
    assert not any((tmp_path / name).exists() for name in left)
    code, lines = drive(capsys)
    assert (code, lines[0]["ran"]) == (0, "work")
    assert committed(tmp_path) == ["questions: work q=x/a=y"] * 2 + ["tree"]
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


def test_a_turn_on_a_tree_another_turn_holds_launches_nothing_and_names_the_holder(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    with drive_module.held((tmp_path / "questions").resolve()) as holder:
        assert holder is None
        code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, ["locked"])
    assert lines[0]["held-by"] == {"pid": os.getpid(), "since": ANY}
    assert argv(1) is None
    assert drive(capsys)[0] == 0, "the lock is released with its holder"


def test_a_locked_turn_is_a_line_of_the_held_back_record(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    with drive_module.held((tmp_path / "questions").resolve()):
        _ = drive(capsys)
    (line,) = [json.loads(x) for x in bounds.held_back_record().read_text().splitlines()]
    assert (line["by"], line["event"], line["tree"]) == ("ratchet drive", "locked", "questions")


def test_a_turn_launches_nothing_when_the_machine_has_too_little_left(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    _ = tree(tmp_path)
    monkeypatch.setitem(bounds.READERS, "statvfs-bytes", lambda _: 1024)
    code, lines = drive(capsys)
    assert (code, stops(lines)) == (1, ["machine"])
    assert lines[0]["left"]["free-bytes"]["left"] == 1024  # pyright: ignore[reportIndexIssue]
    assert argv(1) is None
    (line,) = [json.loads(x) for x in bounds.held_back_record().read_text().splitlines()]
    assert line["event"] == "machine-refused"
