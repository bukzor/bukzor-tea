"""`bin/boxed` as launched: what it refuses, what it binds, what it passes, and what the environment lends.

[!DRAFT] agent-authored 2026-12-15, unit 026 (mutation pass, package box), vetoable.

Each test observes the real box (bubblewrap) from inside with `bash`, `python3` or `git` in place
of `claude`; no model. The login is a synthetic file in a throwaway HOME (only the expiry key,
no token), so these tests need neither the owner's login nor its freshness. Skipped where the
box cannot run here (no `bwrap`, no `claude` on the PATH, no Homebrew prefix).
"""

import json
import os
import re
import shutil
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

import pytest
from box import boxed as box_module
from box.boxed import BOXED, COPY, GIT, RUN

BREW = Path("/home/linuxbrew/.linuxbrew")
CLAUDE = shutil.which("claude")

pytestmark = pytest.mark.skipif(
    not (shutil.which("bwrap") and CLAUDE and BREW.is_dir()),
    reason="no bwrap, claude or Homebrew prefix here: there is no box to launch",
)


def name(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", text)


def login(home: Path, ttl: float) -> None:
    """A login file that says only when it expires, `ttl` seconds from now; no token."""
    (home / ".claude").mkdir(parents=True, exist_ok=True)
    expires = int((time.time() + ttl) * 1000)
    _ = (home / ".claude/.credentials.json").write_text(
        json.dumps({"claudeAiOauth": {"expiresAt": expires}})
    )


@dataclass
class World:
    """A repository with a tree in it, a throwaway home, and a way to launch `bin/boxed`."""

    tmp: Path
    repo: Path
    tree: Path
    work: Path
    home: Path
    transcripts: Path

    def run(
        self,
        *command: str,
        args: list[str] | None = None,
        cwd: Path | None = None,
        env: dict[str, str | None] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        """Launch `bin/boxed` (its arguments `args`, else the tree and `work`) around `command`."""
        given = {
            k: v
            for k, v in os.environ.items()
            if not k.startswith("BOXED_") and k != "ANTHROPIC_BASE_URL"
        }
        given |= {"HOME": str(self.home), "BOXED_TRANSCRIPTS": str(self.transcripts)}
        for key, value in (env or {}).items():
            if value is None:
                _ = given.pop(key, None)
            else:
                given[key] = value
        argv = args if args is not None else [str(self.tree), str(self.work)]
        return subprocess.run(
            [str(BOXED), *argv, "--", *command],
            cwd=cwd or self.tree,
            env=given,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )

    def out(self, *command: str, **kw) -> str:
        done = self.run(*command, **kw)
        assert done.returncode == 0, done.stderr
        return done.stdout


def sh(script: str) -> tuple[str, str, str]:
    return ("bash", "-c", script)


@pytest.fixture
def world(tmp_path: Path) -> World:
    repo = tmp_path / "repo"
    tree = repo / "tree"
    (tree / "work").mkdir(parents=True)
    _ = (tree / "notes.txt").write_text("host\n")
    home = tmp_path / "home"
    login(home, 10_000)
    for step in (
        ["init", "-q"],
        ["add", "tree/notes.txt"],
        ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "one"],
    ):
        _ = subprocess.run(["git", "-C", str(repo), *step], check=True, capture_output=True)
    return World(tmp_path, repo, tree, tree / "work", home, tmp_path / "ts")


# --- what it refuses, before anything is launched ---------------------------------------------


def test_the_box_refuses_a_bad_command_line_with_usage_and_status_2(world: World):
    t, w = str(world.tree), str(world.work)
    for argv in ([], [t], [t, w], [t, w, "--"], [t, w, "-x", "true"], [t, w, "x", "--", "true"]):
        done = subprocess.run(
            [str(BOXED), *argv], capture_output=True, text=True, env=os.environ, check=False
        )
        assert (done.returncode, done.stdout, done.stderr) == (
            2,
            "",
            "usage: boxed TREE_ROOT WRITABLE_DIR -- COMMAND...\n",
        ), argv


def refused(done: subprocess.CompletedProcess[str], message: str, status: int = 1) -> None:
    assert (done.returncode, done.stdout, done.stderr) == (status, "", message + "\n")


def test_the_box_refuses_a_tree_or_writable_that_is_not_a_directory(world: World):
    gone = world.tmp / "gone"
    refused(
        world.run("echo", "ran", args=[str(gone), str(world.work)]),
        f"boxed: tree root is not a directory: {gone}",
    )
    refused(
        world.run("echo", "ran", args=[str(world.tree), str(gone)]),
        f"boxed: writable dir is not a directory: {gone}",
    )
    file = world.tree / "notes.txt"
    refused(
        world.run("echo", "ran", args=[str(world.tree), str(file)]),
        f"boxed: writable dir is not a directory: {file}",
    )


def test_the_box_refuses_a_writable_directory_outside_the_tree(world: World):
    sibling = world.repo / "tree-other"  # its name starts with the tree's
    sibling.mkdir()
    for outside in (sibling, world.repo, world.tmp):
        refused(
            world.run("echo", "ran", args=[str(world.tree), str(outside)]),
            f"boxed: {outside} is not under {world.tree}",
        )


def test_the_box_lets_the_writable_directory_be_the_tree_itself(world: World):
    done = world.run("bash", "-c", "echo mine > made.txt && echo ok", args=[str(world.tree)] * 2)
    assert (done.returncode, done.stdout, done.stderr) == (0, "ok\n", "")
    assert (world.tree / "made.txt").read_text() == "mine\n"


def test_the_box_refuses_a_tree_that_is_in_no_repository(world: World):
    loose = world.tmp / "loose"
    (loose / "work").mkdir(parents=True)
    done = world.run(
        "echo", "ran", args=[str(loose), str(loose / "work")],
        env={"GIT_CEILING_DIRECTORIES": str(world.tmp)},
    )  # fmt: skip
    assert (done.returncode, done.stdout) == (1, "")
    assert done.stderr.endswith(f"boxed: tree root is not in a git repository: {loose}\n")


def test_the_box_refuses_when_no_claude_is_on_the_path(world: World):
    tools = world.tmp / "tools"
    tools.mkdir()
    for tool in ("env", "bash", "dirname", "readlink", "git"):
        found = shutil.which(tool)
        assert found
        (tools / tool).symlink_to(found)
    refused(world.run("echo", "ran", env={"PATH": str(tools)}), "boxed: no claude on PATH")


def test_the_box_names_the_path_it_cannot_bind_before_launching(world: World):
    missing = world.tmp / "no-login-home"
    missing.mkdir()
    refused(
        world.run("echo", "ran", env={"HOME": str(missing)}),
        f"boxed: cannot bind, path does not exist: {missing}/.claude/.credentials.json",
    )
    copy = world.tmp / "no-copy"
    refused(
        world.run("echo", "ran", env={COPY: str(copy)}),
        f"boxed: cannot bind, path does not exist: {copy}",
    )
    gone = world.tmp / "no-git"
    refused(
        world.run("echo", "ran", env={GIT: str(gone)}),
        f"boxed: cannot bind, path does not exist: {gone}",
    )


def test_the_box_refuses_a_login_that_expires_within_15_minutes_and_not_one_that_lasts(
    world: World,
):
    login(world.home, 800)
    done = world.run("echo", "ran")
    assert (done.returncode, done.stdout) == (1, "")
    assert re.fullmatch(
        r"boxed: login expires in (79\d|800)s; run claude outside the box once to renew it\n",
        done.stderr,
    ), done.stderr
    login(world.home, 1000)
    assert world.out("echo", "ran") == "ran\n"
    login(world.home, -5000)  # already expired
    assert world.run("echo", "ran").returncode == 1


def test_the_box_says_nothing_about_the_login_but_when_it_expires(world: World):
    login(world.home, 100)
    done = world.run("echo", "ran")
    token = "TOKEN-SHOULD-NEVER-SHOW"
    _ = (world.home / ".claude/.credentials.json").write_text(
        json.dumps(
            {"claudeAiOauth": {"expiresAt": int((time.time() + 100) * 1000), "accessToken": token}}
        )
    )
    again = world.run("echo", "ran")
    assert token not in again.stdout + again.stderr and done.returncode == again.returncode == 1


# --- what it passes on to the command -----------------------------------------------------------


def test_the_command_runs_with_its_arguments_intact_and_its_exit_status_passed_through(
    world: World,
):
    assert world.out("printf", "<%s>", "a b", "", "c  d", "--", "-x") == "<a b><><c  d><--><-x>"
    done = world.run(*sh("exit 7"))
    assert done.returncode == 7
    assert world.run("false").returncode == 1


def test_the_command_runs_in_the_callers_directory_at_its_real_path(world: World):
    elsewhere = world.tmp / "elsewhere/deeper"
    elsewhere.mkdir(parents=True)
    assert world.out("pwd", cwd=elsewhere).strip() == str(elsewhere)
    assert world.out("pwd", cwd=world.work).strip() == str(world.work)
    link = world.tmp / "link"
    link.symlink_to(elsewhere)
    got = world.out("pwd", cwd=link, env={"PWD": str(link)}).strip()  # a shell would say `link`
    assert got == str(elsewhere)


def test_the_command_inherits_stdin(world: World):
    done = subprocess.run(
        [str(BOXED), str(world.tree), str(world.work), "--", "cat"],
        input="from the caller\n",
        env={**os.environ, "HOME": str(world.home)},
        cwd=world.tree,
        capture_output=True,
        text=True,
        check=False,
    )
    assert (done.returncode, done.stdout) == (0, "from the caller\n"), done.stderr


def environment(world: World, env: dict[str, str | None] | None = None) -> dict[str, str]:
    lines = world.out(*sh("env -0"), env=env).split("\0")
    return dict(line.split("=", 1) for line in lines if line)


def test_the_command_has_only_the_environment_the_box_sets(world: World):
    shell = {"PWD", "SHLVL", "_", "OLDPWD"}
    got = environment(world, {"BOXED_TEST_HOST_VARIABLE": "x", "LANG": "C"})
    for key in shell:
        _ = got.pop(key, None)
    assert got == {
        "HOME": str(world.home),
        "TMPDIR": "/tmp",
        "UV_CACHE_DIR": "/tmp/uv-cache",
        "PATH": f"{world.home}/.local/bin:/usr/bin:/bin:{BREW}/bin",
    }


def test_the_base_url_is_passed_on_when_set_and_only_then(world: World):
    url = "http://localhost:8080/some path?x=1"
    assert environment(world, {"ANTHROPIC_BASE_URL": url})["ANTHROPIC_BASE_URL"] == url
    assert "ANTHROPIC_BASE_URL" not in environment(world)
    assert environment(world, {"ANTHROPIC_BASE_URL": ""}).get("ANTHROPIC_BASE_URL") is None


def test_claude_is_on_the_boxs_path_as_the_one_the_caller_has(world: World):
    assert CLAUDE
    got = world.out(*sh("readlink -f $(command -v claude)")).strip()
    assert got == str(Path(CLAUDE).resolve())
    assert world.out(*sh("command -v claude")).strip() == f"{world.home}/.local/bin/claude"
    assert world.out(*sh("command -v git jq uv")).split() == [
        "/usr/bin/git",
        f"{BREW}/bin/jq",
        f"{BREW}/bin/uv",
    ]


# --- what it keeps apart from the host ----------------------------------------------------------


def namespaces(world: World | None) -> dict[str, str]:
    kinds = ("pid", "ipc", "uts", "user", "mnt", "cgroup", "net")
    script = "for n in %s; do echo $n $(readlink /proc/self/ns/$n); done" % " ".join(kinds)
    if world:
        text = world.out(*sh(script))
    else:
        text = subprocess.run(["bash", "-c", script], capture_output=True, text=True).stdout
    return dict(line.split(" ", 1) for line in text.splitlines())


def test_the_box_shares_the_hosts_network_and_nothing_else_of_its_namespaces(world: World):
    host, box = namespaces(None), namespaces(world)
    assert {k for k in host if host[k] == box[k]} == {"net"}


def test_the_box_dies_with_its_parent(world: World):
    marker = "7123"  # a sleep no one else is running
    holder = world.tmp / "holder.py"
    _ = holder.write_text(
        "import os, subprocess, sys\n"
        "p = subprocess.Popen(sys.argv[1:], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,"
        " stderr=subprocess.DEVNULL)\n"
        "print(p.pid, flush=True)\n"
        "import time; time.sleep(2)\n"
        "os._exit(0)\n"
    )
    done = subprocess.run(
        [
            "python3", str(holder), str(BOXED), str(world.tree), str(world.work), "--",
            "sleep", marker,
        ],
        env={**os.environ, "HOME": str(world.home)}, cwd=world.tree,
        capture_output=True, text=True, timeout=60, check=False,
    )  # fmt: skip
    pid = int(done.stdout.split()[0])
    for _ in range(100):
        if not Path(f"/proc/{pid}").exists():
            break
        time.sleep(0.1)
    else:
        os.kill(pid, 9)
        pytest.fail("the box outlived its parent")


def test_the_box_has_no_controlling_terminal(world: World):
    import fcntl
    import termios

    master, slave = os.openpty()

    def take_terminal() -> None:
        fcntl.ioctl(0, termios.TIOCSCTTY, 0)

    try:
        done = subprocess.run(
            [str(BOXED), str(world.tree), str(world.work), "--", "bash", "-c",
             "echo injected > /dev/tty 2>/dev/null && echo has-tty || echo no-tty"],
            stdin=slave, capture_output=True, text=True, timeout=60, check=False,
            env={**os.environ, "HOME": str(world.home)}, cwd=world.tree,
            start_new_session=True, preexec_fn=take_terminal,
        )  # fmt: skip
    finally:
        os.close(slave)
        os.close(master)
    assert (done.returncode, done.stdout) == (0, "no-tty\n"), done.stderr


# --- what it binds, and how ---------------------------------------------------------------------


def mounts(world: World, **kw) -> dict[str, bool]:
    """Mount point -> writable, as the command sees them, but for `/proc`, `/dev` and the host's own mounts under `/usr`."""
    rows = world.out(*sh("awk '{print $5, $6}' /proc/self/mountinfo"), **kw).splitlines()
    found: dict[str, bool] = {}
    for row in rows:
        point, options = row.split(" ", 1)
        if point.startswith(("/usr/", "/proc", "/dev")):  # /usr's own sub-mounts: the host's
            continue
        found[point] = options.split(",")[0] == "rw"
    return found


def lent(world: World, tree: Path | None = None) -> dict[str, bool]:
    """What `bin/boxed` binds for a default launch, and whether writable."""
    tree = tree or world.tree
    assert CLAUDE
    agents = sorted((BOXED.parent.parent / ".claude/agents").glob("task-*.md"))
    expect = {
        "/": False,
        "/usr": False,
        "/tmp": True,
        str(world.home): False,
        f"{world.home}/.claude": True,
        f"{world.home}/.claude/.credentials.json": False,
        str(Path(CLAUDE).resolve()): False,
        str(tree): False,
        str(tree / "work"): True,
        str(BREW): False,
        f"{tree.parent}/packages/record/src/record/schema": False,
        f"{world.home}/.claude/boxed/remind.py": False,
        f"{world.home}/.claude/boxed/bounds.yaml": False,
    }
    expect |= {f"{tree.parent}/.claude/agents/{a.name}": False for a in agents}
    return expect


def test_a_default_launch_binds_exactly_the_lent_paths_and_writes_only_where_lent(world: World):
    assert mounts(world) == lent(world)


def test_every_launch_binds_the_task_role_definitions_and_no_other_agent_file(world: World):
    agents = BOXED.parent.parent / ".claude/agents"
    assert sorted(a.name for a in agents.glob("*.md")) != sorted(
        a.name for a in agents.glob("task-*.md")
    ), "this test needs a role definition that is not a task one (the sittings')"
    seen = world.out(*sh(f"ls {world.repo}/.claude/agents")).split()
    assert seen == sorted(a.name for a in agents.glob("task-*.md"))


def test_the_schemas_are_the_measure2_ones_at_their_real_path_whatever_the_tree(world: World):
    here = BOXED.parent.parent / "packages/record/src/record/schema"
    box = f"{world.repo}/packages/record/src/record/schema"
    mine = world.out(*sh(f"cd {box} && sha256sum * | sort -k2")).strip()
    theirs = subprocess.run(
        f"cd {here} && sha256sum * | sort -k2", shell=True, capture_output=True, text=True
    ).stdout.strip()
    assert mine == theirs != ""


def test_the_tree_is_read_only_and_only_the_writable_directory_takes_writes(world: World):
    script = (
        "for f in notes.txt new.txt work/ok.txt ../outside.txt; do "
        '(echo x > $f) 2>/dev/null && echo "wrote $f" || echo "refused $f"; done'
    )
    assert world.out(*sh(script)).splitlines() == [
        "refused notes.txt",
        "refused new.txt",
        "wrote work/ok.txt",
        "refused ../outside.txt",
    ]
    assert (world.work / "ok.txt").read_text() == "x\n"
    assert (world.tree / "notes.txt").read_text() == "host\n"
    assert not (world.tree / "new.txt").exists() and not (world.repo / "outside.txt").exists()


def test_what_the_box_shows_of_the_host_is_the_lent_paths_and_the_way_to_them(world: World):
    script = (
        "find / -xdev -mindepth 1 \\( -path /usr -o -path /proc -o -path /dev "
        f"-o -path {BREW} -o -path {world.tree} \\) -prune -o -print; find {world.tree} -maxdepth 1"
    )
    shown = {line for line in world.out(*sh(script)).splitlines()}
    # every directory of the box other than its own mounts: ancestors of the lent paths
    allowed: set[str] = {"/bin", "/lib", "/lib64", "/sbin", "/usr", "/proc", "/dev", "/tmp"}
    for path in lent(world):
        for parent in Path(path).parents:
            allowed.add(str(parent))
        allowed.add(path)
    allowed |= {str(world.tree), str(world.work), str(world.tree / "notes.txt")}
    allowed |= {f"{world.home}/.local/bin/claude", f"{world.home}/.local/bin"}
    allowed |= {f"{world.home}/.local", f"{world.home}/.claude/projects"}
    allowed |= {f"{world.home}/.claude/projects/{name(str(world.tree))}"}
    allowed |= {str(p) for p in world.tree.glob("*")}
    extra = {p for p in shown if p not in allowed and not p.startswith(f"{BREW}")}
    assert extra == set(), sorted(extra)


def test_the_boxs_private_tmp_and_claude_directory_start_empty_and_are_lost_at_exit(world: World):
    _ = world.out(*sh("echo x > /tmp/a; echo y > ~/.claude/b; mkdir ~/.claude/c"))
    assert world.out(*sh("ls -A /tmp")) == ""
    assert world.out(*sh("ls -A ~/.claude")).split() == [".credentials.json", "boxed", "projects"]
    assert not Path("/tmp/a").exists() and not (world.home / ".claude/b").exists()


# --- BOXED_COPY ---------------------------------------------------------------------------------


def make_copy(world: World) -> Path:
    """A copy of the tree that differs from it, as the view of a run does."""
    copy = world.tmp / "copy"
    (copy / "work").mkdir(parents=True)
    _ = (copy / "notes.txt").write_text("copy\n")
    _ = (copy / "work/in-copy.txt").write_text("c\n")
    _ = (world.work / "in-tree.txt").write_text("t\n")
    return copy


def test_a_copy_is_shown_at_the_trees_path_and_the_tree_itself_is_not_mounted(world: World):
    copy = make_copy(world)
    got = world.out(*sh("cat notes.txt; ls work"), env={COPY: str(copy)})
    assert got.split() == ["copy", "in-copy.txt"]
    assert mounts(world, env={COPY: str(copy)}) == lent(world)


def test_with_a_copy_the_run_writes_the_copy_and_never_the_tree(world: World):
    copy = make_copy(world)
    script = "echo x > work/new.txt && echo wrote-work; (echo x > notes.txt) 2>/dev/null || echo ro; cat work/new.txt"
    assert world.out(*sh(script), env={COPY: str(copy)}).split() == ["wrote-work", "ro", "x"]
    assert (copy / "work/new.txt").read_text() == "x\n"
    assert (copy / "notes.txt").read_text() == "copy\n"
    assert sorted(p.name for p in world.work.iterdir()) == ["in-tree.txt"]
    assert (world.tree / "notes.txt").read_text() == "host\n"


def test_with_a_copy_the_writable_directory_is_its_counterpart_in_the_copy(world: World):
    copy = make_copy(world)
    (world.work / "deeper").mkdir()
    (copy / "work/deeper").mkdir()
    _ = (copy / "work/deeper/marker.txt").write_text("m\n")
    args = [str(world.tree), str(world.work / "deeper")]
    seen = world.out("ls", "-A", str(world.work / "deeper"), args=args, env={COPY: str(copy)})
    assert seen == "marker.txt\n"
    wrote = world.out(
        *sh("echo y > marker2.txt; ls"), cwd=world.work / "deeper", args=args, env={COPY: str(copy)}
    )
    assert wrote.split() == ["marker.txt", "marker2.txt"]
    assert (copy / "work/deeper/marker2.txt").exists() and not (copy / "work/marker2.txt").exists()


def test_a_copy_may_be_named_by_a_relative_path_or_a_link(world: World):
    copy = make_copy(world)
    (world.tmp / "link").symlink_to(copy)
    for spelled in ("../../../copy", str(world.tmp / "link")):
        assert world.out(*sh("cat ../notes.txt"), cwd=world.work, env={COPY: spelled}) == "copy\n"


def test_a_copy_lets_git_find_its_repository_across_filesystems(world: World):
    copy = make_copy(world)
    assert environment(world, {COPY: str(copy)})["GIT_DISCOVERY_ACROSS_FILESYSTEM"] == "1"
    assert "GIT_DISCOVERY_ACROSS_FILESYSTEM" not in environment(world)


# --- BOXED_GIT ----------------------------------------------------------------------------------


def lend_git(repo: Path, into: Path) -> Path:
    git = into / "lent.git"
    _ = shutil.copytree(repo / ".git", git)
    return git


def commit_repo(path: Path) -> None:
    for step in (
        ["init", "-q"],
        ["add", "."],
        ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "r"],
    ):
        _ = subprocess.run(["git", "-C", str(path), *step], check=True, capture_output=True)


def test_no_git_directory_exists_in_the_box_unless_one_is_lent(world: World):
    copy = make_copy(world)
    envs: list[dict[str, str | None]] = [{}, {COPY: str(copy)}]
    for env in envs:
        listed = world.out("ls", "-A", str(world.repo), str(world.tree), env=env)
        assert ".git" not in listed.split(), env
        done = world.run(*sh("git log 2>&1"), env=env)
        assert "not a git repository" in done.stdout and done.returncode != 0, env


def test_a_lent_git_directory_is_the_repositorys_dot_git_read_only(world: World):
    git = lend_git(world.repo, world.tmp)
    copy = make_copy(world)
    env = {COPY: str(copy), GIT: str(git)}
    script = (
        f"cd {world.tree}; git show HEAD:tree/notes.txt; "
        f"(echo x > {world.repo}/.git/new) 2>/dev/null || echo ro; ls -A {world.repo} {world.tree}"
    )
    got = world.out(*sh(script), env=env).split()
    assert (
        got[:2] == ["host", "ro"] and got.count(".git") == 1
    ), got  # at the repository, not the tree
    assert mounts(world, env=env) == lent(world) | {f"{world.repo}/.git": False}
    assert not (git / "new").exists() and not (copy / ".git").exists()


def test_a_lent_git_directory_without_a_copy_is_bound_at_the_repository(world: World):
    git = lend_git(world.repo, world.tmp)
    script = (
        f"git --git-dir={world.repo}/.git show HEAD:tree/notes.txt; ls -A {world.repo} {world.tree}"
    )
    got = world.out(*sh(script), env={GIT: str(git)}).split()
    assert got[0] == "host" and got.count(".git") == 1


def test_where_the_tree_is_the_repository_root_a_copy_gets_a_mount_point_for_the_lent_git(
    world: World,
):
    root = world.tmp / "rootrepo"
    (root / "work").mkdir(parents=True)
    _ = (root / "f.txt").write_text("f\n")
    commit_repo(root)
    copy = world.tmp / "rootcopy"
    (copy / "work").mkdir(parents=True)
    _ = (copy / "f.txt").write_text("copy\n")
    git = lend_git(root, world.tmp)
    args = [str(root), str(root / "work")]
    got = world.out(
        *sh("git show HEAD:f.txt; cat f.txt; ls -A | sort | tr '\\n' ' '"),
        args=args, cwd=root, env={COPY: str(copy), GIT: str(git)},
    )  # fmt: skip
    assert got.split() == ["f", "copy", ".git", "f.txt", "work"]
    assert list((copy / ".git").iterdir()) == []  # on the host the copy holds only the mount point


def test_a_relative_git_directory_is_found_from_the_callers_directory(world: World):
    git = lend_git(world.repo, world.tmp)
    copy = make_copy(world)
    rel = os.path.relpath(git, world.work)
    got = world.out(
        *sh(f"git -C {world.tree} show HEAD:tree/notes.txt"),
        cwd=world.work,
        env={COPY: str(copy), GIT: rel},
    )
    assert got == "host\n"


# --- BOXED_RUN and the transcript store ---------------------------------------------------------


def stored(world: World) -> list[str]:
    return sorted(
        str(p.relative_to(world.transcripts)) for p in world.transcripts.rglob("*") if p.is_file()
    )


def test_a_runs_transcripts_are_kept_per_tree_and_per_sanitised_run_id(world: World):
    run = "r/1 ../x.y"
    _ = world.out(*sh("echo kept > ~/.claude/projects/s.jsonl"), env={RUN: run})
    assert name(run) == "r-1----x-y"
    assert stored(world) == [f"{name(str(world.tree))}/r-1----x-y/s.jsonl"]
    assert not (world.tmp / "x.y").exists() and not (world.transcripts / "x.y").exists()


def test_the_run_id_alone_decides_which_run_finds_the_transcripts(world: World):
    _ = world.out(*sh("echo one > ~/.claude/projects/s"), env={RUN: "a"})
    assert world.out(*sh("cat ~/.claude/projects/s"), env={RUN: "a"}) == "one\n"
    assert world.out(*sh("ls ~/.claude/projects"), env={RUN: "b"}) == ""
    assert world.out(*sh("ls ~/.claude/projects"), env={RUN: "a-"}) == ""


def test_the_run_stores_are_per_tree_too(world: World):
    other = world.repo / "other"
    (other / "work").mkdir(parents=True)
    _ = world.out(*sh("echo one > ~/.claude/projects/s"), env={RUN: "a"})
    args = [str(other), str(other / "work")]
    assert world.out(*sh("ls ~/.claude/projects"), args=args, env={RUN: "a"}) == ""


def test_the_transcript_store_is_one_more_writable_mount_with_a_run_id_and_none_without(
    world: World,
):
    assert mounts(world, env={RUN: "r1"}) == lent(world) | {f"{world.home}/.claude/projects": True}
    assert not world.transcripts.exists() or stored(world) == []


def test_without_a_run_id_the_store_is_a_private_directory_named_for_the_cwd(world: World):
    here = name(str(world.tree))
    assert world.out(*sh("ls -A ~/.claude/projects")).split() == [here]
    _ = world.out(*sh(f"echo kept > ~/.claude/projects/{here}/s"))
    assert world.out(*sh("ls -A ~/.claude/projects/*")) == ""
    assert not world.transcripts.exists()


def test_the_transcripts_function_names_the_directory_the_box_keeps_a_run_in(
    world: World, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setenv("BOXED_TRANSCRIPTS", str(world.transcripts))
    _ = world.out(*sh("echo kept > ~/.claude/projects/s"), env={RUN: "run 1.x"})
    kept = box_module.transcripts(world.tree, "run 1.x")
    assert (kept / "s").read_text() == "kept\n"
    assert kept == world.transcripts / name(str(world.tree)) / "run-1-x"


def test_without_a_transcripts_directory_the_default_store_is_measure2s_transcripts(
    world: World, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.delenv("BOXED_TRANSCRIPTS", raising=False)
    run = f"unit-026-{os.getpid()}"
    kept = box_module.MEASURE2 / "transcripts" / name(str(world.tree))
    assert not kept.exists()
    try:
        for unset in (None, ""):  # an empty value is as good as none, as in the box
            _ = world.out(
                *sh("echo kept > ~/.claude/projects/s"), env={RUN: run, "BOXED_TRANSCRIPTS": unset}
            )
            assert (kept / run / "s").read_text() == "kept\n"
            assert box_module.transcripts(world.tree, run) == kept / run
            os.unlink(kept / run / "s")
    finally:
        shutil.rmtree(kept)


# --- the `transcripts` function itself ----------------------------------------------------------


def test_transcripts_follows_the_environment_and_measure2_as_the_box_does(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    root = tmp_path / "a b" / "tree_x"
    root.mkdir(parents=True)
    monkeypatch.setenv("BOXED_TRANSCRIPTS", str(tmp_path / "ts"))
    assert box_module.transcripts(root, "r.1") == tmp_path / "ts" / name(str(root)) / "r-1"
    link = tmp_path / "link"
    link.symlink_to(root)
    assert box_module.transcripts(link, "r") == tmp_path / "ts" / name(str(root)) / "r"
    for unset in (None, ""):
        if unset is None:
            monkeypatch.delenv("BOXED_TRANSCRIPTS")
        else:
            monkeypatch.setenv("BOXED_TRANSCRIPTS", unset)
        want = box_module.MEASURE2 / "transcripts" / name(str(root)) / "r"
        assert box_module.transcripts(root, "r") == want


def test_the_box_program_is_bin_boxed_of_this_measure2():
    assert box_module.MEASURE2 == Path(__file__).resolve().parents[3]
    assert box_module.BOXED == box_module.MEASURE2 / "bin/boxed"
    assert os.access(BOXED, os.X_OK) and BOXED.read_text().startswith("#!/usr/bin/env bash")


def test_the_names_of_the_lending_variables_are_the_ones_the_box_reads():
    script = BOXED.read_text()
    for var in (box_module.COPY, box_module.GIT, box_module.RUN, "BOXED_TRANSCRIPTS"):
        assert "${" + var + ":-" in script
    assert {box_module.COPY, box_module.GIT, box_module.RUN} == {
        "BOXED_COPY",
        "BOXED_GIT",
        "BOXED_RUN",
    }
