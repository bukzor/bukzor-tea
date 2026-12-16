"""`bin/boxed` with `BOXED_OVERLAY`: the tree writable over a memory layer, one directory kept.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.

As `test_boxed_launch.py`: the real box, observed from inside with `bash` and `git`; no model.
"""

import subprocess

from test_boxed_launch import World, login, refused, sh
from test_boxed_launch import pytestmark as pytestmark  # skipped where there is no box
from test_boxed_launch import world as world  # the fixture

OVERLAY: dict[str, str | None] = {"BOXED_OVERLAY": "1"}


def test_writes_in_the_tree_are_forgotten_and_the_writable_directory_is_kept(world: World):
    script = "echo inner > notes.txt; echo new > made.txt; cat notes.txt; echo kept > work/k.txt"
    assert world.out(*sh(script), env=OVERLAY) == "inner\n"
    assert (world.tree / "notes.txt").read_text() == "host\n"
    assert not (world.tree / "made.txt").exists()
    assert (world.work / "k.txt").read_text() == "kept\n"


def test_the_repositorys_history_is_readable_and_what_git_writes_is_forgotten(world: World):
    assert world.out("git", "log", "--format=%s", env=OVERLAY) == "one\n"
    script = "echo x >> notes.txt; git -c user.name=t -c user.email=t@t commit -qam two; git log --format=%s; touch $(git rev-parse --git-dir)/x"
    assert world.out(*sh(script), env=OVERLAY) == "two\none\n"
    assert git_log(world) == "one\n"
    assert not (world.repo / ".git/x").exists()


def git_log(world: World) -> str:
    return subprocess.run(
        ["git", "-C", str(world.repo), "log", "--format=%s"], capture_output=True, text=True
    ).stdout


def test_a_repository_the_command_makes_is_its_own(world: World):
    script = "cd /tmp && git init -q r && cd r && echo a > a && git add a && git -c user.name=t -c user.email=t@t commit -qm x && git log --format=%s"
    assert world.out(*sh(script), env=OVERLAY) == "x\n"


def test_hidden_paths_are_shown_empty_and_a_hidden_git_is_not_lent(world: World):
    (world.tree / "plan").mkdir()
    _ = (world.tree / "plan/secret.md").write_text("s\n")
    hide = f"{world.tree / 'plan'}\n{world.tree / 'notes.txt'}\n{world.repo / '.git'}"
    seen = world.out(
        *sh("ls -A plan; wc -c < notes.txt; git log 2>&1 || true"),
        env={**OVERLAY, "BOXED_HIDE": hide},
    )
    assert seen.splitlines()[0] == "0", seen
    assert "not a git repository" in seen
    assert (world.tree / "plan/secret.md").exists()


def test_a_tree_that_holds_measure_is_refused(world: World):
    (world.repo / "measure").mkdir()
    done = world.run("true", args=[str(world.repo), str(world.work)], env=OVERLAY)
    refused(done, f"boxed: {world.repo} holds {world.repo}/measure, which is never shown")


def test_overlay_does_not_mix_with_a_copy_and_hiding_needs_it(world: World):
    refused(
        world.run("true", env={**OVERLAY, "BOXED_COPY": str(world.tree)}),
        "boxed: BOXED_OVERLAY lends the tree itself; not with BOXED_COPY or BOXED_GIT",
    )
    refused(
        world.run("true", env={"BOXED_HIDE": str(world.tree / "notes.txt")}),
        "boxed: BOXED_HIDE needs BOXED_OVERLAY",
    )
    outside = world.tmp / "elsewhere"
    refused(
        world.run("true", env={**OVERLAY, "BOXED_HIDE": str(outside)}),
        f"boxed: cannot hide {outside}: not under {world.tree}",
    )


def test_the_login_must_outlast_the_seconds_the_command_is_given(world: World):
    login(world.home, 2_000)
    assert world.run("true", env={**OVERLAY, "BOXED_SECONDS": "1000"}).returncode == 0
    done = world.run("true", env={**OVERLAY, "BOXED_SECONDS": "3000"})
    assert done.returncode == 1 and "login expires in" in done.stderr


def test_nothing_of_the_repository_but_the_tree_and_its_git_is_shown(world: World):
    (world.repo / "beside").mkdir()
    _ = (world.repo / "beside/x").write_text("x\n")
    seen = world.out(*sh(f"ls -A {world.repo}"), env=OVERLAY).split()
    assert sorted(seen) == [".git", "tree"]


def test_git_speaks_of_the_tree_alone_and_runs_no_hook_of_the_repository(world: World):
    (world.repo / "beside").mkdir()
    _ = (world.repo / "beside/x").write_text("x\n")
    (world.repo / ".git/hooks").mkdir(exist_ok=True)
    hook = world.repo / ".git/hooks/post-index-change"
    _ = hook.write_text("#!/bin/sh\necho HOOK-RAN >&2\n")
    hook.chmod(0o755)
    for step in (
        ["add", "beside/x"],
        ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "2"],
    ):
        _ = subprocess.run(["git", "-C", str(world.repo), *step], check=True, capture_output=True)
    done = world.run(
        *sh("git status --short; echo y >> notes.txt; git status --short"), env=OVERLAY
    )
    assert (done.returncode, done.stdout) == (0, " M notes.txt\n")
    assert "HOOK-RAN" not in done.stderr
