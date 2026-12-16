"""`unit`, end to end in the real box (overlay mode) with a scripted stand-in for `claude`.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.

The stand-in runs inside the box as the worker would: it writes `report.md` in its directory,
changes a file of the tree outside it, says what it saw, and prints a result event. The tree is
a throwaway repository's `tree/` with the unit at `tree/u/`; HOME is a throwaway with a login
file that says only when it expires. No model.
"""

import json
import subprocess
import sys
from argparse import Namespace
from pathlib import Path

import pytest
from launch import bounds, unit

from test_boxed_launch import login
from test_boxed_launch import pytestmark as pytestmark  # skipped where there is no box

STANDIN = """\
#!/usr/bin/python3
import json, os, sys
from pathlib import Path
here = Path.cwd()
(here / "argv.txt").write_text("\\n".join(sys.argv[1:]))
(here / "report.md").write_text("done\\n")
(here / "seen.txt").write_text((here.parent / "notes.txt").read_text())
hidden = here.parent / "plant.patch"
(here / "hidden.txt").write_text(str(hidden.exists() and hidden.stat().st_size))
script = here / "script.json"
steps = json.loads(script.read_text()) if script.exists() else {}
for name, body in steps.get("files", {}).items():
    (here / name).parent.mkdir(parents=True, exist_ok=True)
    (here / name).write_text(body)
result = {"type": "result", "subtype": "success", "is_error": False, "session_id": "s-9",
          "total_cost_usd": 0.0123, "usage": {"input_tokens": 1, "output_tokens": 2}}
print(json.dumps([{"type": "system", "subtype": "init", "session_id": "s-9"}, result]))
"""
PLANT = """\
--- a/tree/notes.txt
+++ b/tree/notes.txt
@@ -1 +1 @@
-host
+planted
"""


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    ).stdout


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A repository with `tree/notes.txt` and the unit `tree/u/brief.md`, committed; the
    stand-in first on PATH; a throwaway HOME with a login; the suite a stand-in that passes."""
    repo = tmp_path / "repo"
    (repo / "tree/u").mkdir(parents=True)
    _ = (repo / "tree/notes.txt").write_text("host\n")
    _ = (repo / "tree/u/brief.md").write_text("Do it.\n")
    _ = (repo / ".gitignore").write_text("__pycache__/\n")
    _ = git(repo, "init", "-q")
    _ = git(repo, "add", ".")
    _ = git(repo, "commit", "-qm", "one")
    bin = tmp_path / "bin"
    bin.mkdir()
    _ = (bin / "claude").write_text(STANDIN)
    (bin / "claude").chmod(0o755)
    home = tmp_path / "home"
    login(home, 10_000)
    monkeypatch.setenv("PATH", f"{bin}:/usr/bin:/bin:/home/linuxbrew/.linuxbrew/bin")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(unit, "SUITE", ["true"])
    return repo


def run(repo: Path, *more: str) -> tuple[dict[str, object], int]:
    args = unit.parse_args(
        [str(repo / "tree/u"), "--model", "m", "--minutes", "1", "--usd", "0.5", *more]
    )
    return unit.unit(args, repo / "tree")


def changes(line: dict[str, object]) -> dict[str, str]:
    found = line["changes"]
    assert isinstance(found, dict)
    return {str(k): str(v) for k, v in found.items()}  # pyright: ignore[reportUnknownVariableType]


def script(repo: Path, **files: str) -> None:
    _ = (repo / "tree/u/script.json").write_text(json.dumps({"files": files}))


def test_a_unit_runs_boxed_its_directory_is_committed_and_the_rest_is_forgotten(repo: Path):
    line, status = run(repo)
    assert (status, line["ended"], line["dollars"], line["session"]) == (0, "done", 0.0123, "s-9")
    kept = line["kept"]
    assert isinstance(kept, list) and {"brief.md", "report.md", "argv.txt"} <= set(map(str, kept))
    assert line["changes"] == {"state": "none"}
    assert git(repo, "status", "--porcelain") == ""
    assert git(repo, "log", "--format=%s", "-1").startswith("tree: unit u, done, ")
    argv = (repo / "tree/u/argv.txt").read_text().splitlines()
    assert argv[argv.index("--agent") + 1] == "unit" and "--dangerously-skip-permissions" in argv
    assert argv[argv.index("--max-budget-usd") + 1] == "0.500000" and argv[-1] == "Begin."
    record = json.loads(Path(str(line["record"])).read_text())
    assert (record["how"], record["session"], record["billed"]["dollars"]) == (
        "done",
        "s-9",
        0.0123,
    )


def test_a_change_outside_the_directory_is_refused_unless_kept_and_kept_only_whole(repo: Path):
    _ = (repo / "tree/u/brief.md").write_text("Change notes.\n")
    (repo / "tree/other").mkdir()
    script(repo, **{"../notes.txt": "worker\n", "../other/x.txt": "x\n"})
    line, status = run(repo)
    assert status == 1 and changes(line)["state"] == "refused"
    assert (repo / "tree/notes.txt").read_text() == "host\n"
    patch = (repo / "tree/u/changes.patch").read_text()
    assert unit.touched(patch) == ["tree/notes.txt", "tree/other/x.txt"]
    line, status = run(repo, "--keep-changes", "notes.txt")
    assert "outside --keep-changes" in changes(line)["why"]
    assert (repo / "tree/notes.txt").read_text() == "host\n"
    line, status = run(repo, "--keep-changes", "notes.txt", "other")
    assert (status, changes(line)["state"]) == (0, "applied")
    assert (repo / "tree/notes.txt").read_text() == "worker\n"
    assert git(repo, "status", "--porcelain") == ""
    assert "tree/other/x.txt" in git(repo, "show", "--name-only", "--format=", "HEAD")


def test_a_kept_change_that_fails_the_suite_is_taken_back_out(
    repo: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setattr(unit, "SUITE", ["false"])
    script(repo, **{"../notes.txt": "worker\n"})
    line, status = run(repo, "--keep-changes", "notes.txt")
    assert (status, changes(line)["state"]) == (1, "failed")
    assert (repo / "tree/notes.txt").read_text() == "host\n"
    assert (repo / "tree/u/changes.patch").exists()


def test_a_planted_patch_is_applied_unseen_and_not_counted_as_the_workers_change(repo: Path):
    _ = (repo / "tree/plant.patch").write_text(PLANT)
    _ = git(repo, "add", "tree/plant.patch")
    _ = git(repo, "commit", "-qm", "plant")
    line, _ = run(repo, "--apply", str(repo / "tree/plant.patch"))
    assert line["ended"] == "done"
    assert (repo / "tree/u/seen.txt").read_text() == "planted\n"
    assert (repo / "tree/u/hidden.txt").read_text() == "0"
    assert not (repo / "tree/u/changes.patch").exists()
    assert (repo / "tree/notes.txt").read_text() == "host\n"


def test_a_brief_the_worker_changes_is_put_back(repo: Path):
    script(repo, **{"brief.md": "Do nothing.\n"})
    line, _ = run(repo)
    assert (repo / "tree/u/brief.md").read_text() == "Do it.\n"
    assert json.loads(Path(str(line["record"])).read_text())["brief-restored"] is True


def test_a_resume_continues_the_session_with_the_message(repo: Path):
    assert run(repo, "--resume")[0]["ended"] == "refused"
    _ = run(repo)
    _ = (repo / "tree/u/message.md").write_text("And more.\n")
    line, _ = run(repo, "--resume")
    argv = (repo / "tree/u/argv.txt").read_text().splitlines()
    assert argv[argv.index("--resume") + 1] == "s-9" and argv[-1] == "And more."
    assert line["ended"] == "done"
    assert "tree/u/message.md" not in git(repo, "status", "--porcelain")


def test_nothing_is_launched_when_the_machine_has_too_little_left(
    repo: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setitem(bounds.READERS, "statvfs-bytes", lambda _: 1)
    line, status = run(repo)
    assert (status, line["ended"]) == (2, "refused")
    assert not (repo / "tree/u/argv.txt").exists()


def test_the_command_is_installed():
    done = subprocess.run(
        [str(Path(sys.executable).parent / "unit"), "--help"], capture_output=True, text=True
    )
    assert done.returncode == 0 and "--keep-changes" in done.stdout


def test_a_directory_outside_the_tree_is_refused(repo: Path, tmp_path: Path):
    args = Namespace(
        **{**vars(unit.parse_args([str(tmp_path), "--model", "m", "--minutes", "1", "--usd", "1"]))}
    )
    assert unit.unit(args, repo / "tree")[0]["ended"] == "refused"


def test_what_the_host_changed_while_the_worker_ran_is_not_counted_as_the_workers(repo: Path):
    # The box's diff of a file the worker never wrote shows the host's edit made meanwhile.
    script(repo, **{"../notes.txt": "worker\n"})
    _ = run(repo)
    _ = (repo / "tree/other.txt").write_text("host, meanwhile\n")
    _ = git(repo, "add", "-N", "tree/other.txt")
    host = git(repo, "diff", "--binary", "--", "tree/other.txt")
    _ = git(repo, "reset", "-q", "tree/other.txt")
    assert host.startswith("diff --git a/tree/other.txt")
    worker = (repo / "tree/u/changes.patch").read_text()
    _ = (repo / "tree/u/changes.patch").write_text(worker + host)
    u = unit.Unit(repo / "tree/u", repo / "tree", repo)
    state, paths = unit.keep_changes(u, ["notes.txt"])
    assert (state["state"], paths) == ("applied", ["tree/notes.txt"])
    assert (repo / "tree/u/changes.patch").read_text() == worker
