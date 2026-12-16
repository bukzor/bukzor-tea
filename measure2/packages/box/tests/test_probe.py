"""The probe, `deliverables/box/probe`, run on the host: it can say what it was written to say.

[!DRAFT] agent-authored 2026-12-15, unit 026 (mutation pass, package box), vetoable.

`test_box_view.py` reads the probe inside the box, where most rows are "refused": a probe that
said "refused" whatever it saw would pass it. Here each row is made true and made false on the
host, in a directory of this test's own, so that each answer is one the probe had to work out.
"""

import importlib.machinery
import importlib.util
import os
import re
import socket
import stat
from pathlib import Path
from types import ModuleType

import pytest

PROBE = Path(__file__).resolve().parents[3] / "deliverables/box/probe"
ROOT = os.geteuid() == 0


def load() -> ModuleType:
    loader = importlib.machinery.SourceFileLoader("box_probe_host", str(PROBE))
    spec = importlib.util.spec_from_loader("box_probe_host", loader)
    assert spec
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


probe = load()
needs_user = pytest.mark.skipif(ROOT, reason="root reads and writes whatever its modes say")


# --- can_create, can_read, readable_by_access ---------------------------------------------------


def test_can_create_is_true_in_a_writable_directory_and_leaves_nothing_behind(tmp_path: Path):
    assert probe.can_create(tmp_path) is True
    assert list(tmp_path.iterdir()) == []


@needs_user
def test_can_create_is_false_where_a_file_cannot_be_made(tmp_path: Path):
    shut = tmp_path / "shut"
    shut.mkdir(mode=0o555)
    assert probe.can_create(shut) is False
    assert probe.can_create(tmp_path / "absent") is False
    assert list(shut.iterdir()) == []


def test_can_read_reads_a_files_first_byte_and_lists_a_directory(tmp_path: Path):
    file = tmp_path / "f"
    _ = file.write_text("x")
    assert probe.can_read(file) is True
    assert probe.can_read(tmp_path) is True
    assert probe.can_read(tmp_path / "absent") is False


@needs_user
def test_can_read_is_false_for_a_file_or_directory_that_does_not_open(tmp_path: Path):
    file = tmp_path / "f"
    _ = file.write_text("x")
    file.chmod(0)
    shut = tmp_path / "shut"
    shut.mkdir()
    (shut / "inside").write_text("x")
    shut.chmod(0)
    try:
        assert (probe.can_read(file), probe.can_read(shut)) == (False, False)
    finally:
        shut.chmod(0o700)


def test_readable_by_access_never_opens_the_file(tmp_path: Path):
    fifo = tmp_path / "fifo"  # opening it for reading would wait for ever for a writer
    os.mkfifo(fifo)
    assert probe.readable_by_access(fifo) is True
    assert probe.readable_by_access(tmp_path / "absent") is False


@needs_user
def test_readable_by_access_is_about_reading_and_not_writing(tmp_path: Path):
    file = tmp_path / "f"
    _ = file.write_text("x")
    file.chmod(stat.S_IRUSR)
    assert probe.readable_by_access(file) is True
    file.chmod(stat.S_IWUSR)
    assert probe.readable_by_access(file) is False


# --- leaks --------------------------------------------------------------------------------------


def listing(monkeypatch: pytest.MonkeyPatch, fs: dict[str, list[str] | None]) -> None:
    def listdir(path: str | Path) -> list[str]:
        names = fs[str(path)]
        if names is None:
            raise PermissionError(path)
        return names

    monkeypatch.setattr(probe.os, "listdir", listdir)


def test_leaks_are_the_entries_beside_the_way_down_to_the_tree(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(probe, "BREW", Path("/h/lb/.lb"))
    listing(
        monkeypatch,
        {
            "/h": ["u", "lb", "stranger1"],
            "/h/u": None,  # unreadable: skipped, and the ones below are still listed
            "/h/u/p": ["tree", "packages", ".claude", "stranger2", ".local"],
        },
    )
    got = probe.leaks(Path("/h/u/p/tree"), Path("/h/nobody"))
    assert got == ["/h/stranger1", "/h/u/p/stranger2", "/h/u/p/.local"]


def test_leaks_in_the_home_directory_but_for_the_two_it_is_lent(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(probe, "BREW", Path("/h/lb/.lb"))
    listing(
        monkeypatch,
        {
            "/h": ["u"],
            "/h/u": ["p", ".claude", ".local", ".ssh", "packages"],
            "/h/u/p": ["tree"],
        },
    )
    assert probe.leaks(Path("/h/u/p/tree"), Path("/h/u")) == ["/h/u/.ssh", "/h/u/packages"]


def test_leaks_do_not_count_the_toolchains_prefix_nor_the_directories_above_it(
    monkeypatch: pytest.MonkeyPatch,
):
    listing(monkeypatch, {"/h": ["u", "lb", "o"], "/h/u": ["p", "prefix", "q"], "/h/u/p": ["tree"]})
    monkeypatch.setattr(probe, "BREW", Path("/h/lb/.lb"))  # `/h/lb` is the way down to it
    assert probe.leaks(Path("/h/u/p/tree"), Path("/nohome")) == ["/h/o", "/h/u/prefix", "/h/u/q"]
    monkeypatch.setattr(probe, "BREW", Path("/h/u/prefix"))  # and it is itself, listed
    assert probe.leaks(Path("/h/u/p/tree"), Path("/nohome")) == ["/h/lb", "/h/o", "/h/u/q"]


def test_leaks_start_below_the_roots_children(monkeypatch: pytest.MonkeyPatch):
    listing(monkeypatch, {"/h": ["u", "x"], "/h/u": ["tree"]})
    assert probe.leaks(Path("/h/u/tree"), Path("/nohome")) == ["/h/x"]
    listing(monkeypatch, {"/h": ["u"], "/h/u": ["tree", "y"]})
    assert probe.leaks(Path("/h/u/tree"), Path("/nohome")) == ["/h/u/y"]


# --- beyond_view --------------------------------------------------------------------------------


def make_tree(root: Path, files: list[str]) -> None:
    for f in files:
        (root / f).parent.mkdir(parents=True, exist_ok=True)
        _ = (root / f).write_text("x")


def test_beyond_view_is_a_regular_file_outside_the_probe_the_writable_dir_and_claude_md(
    tmp_path: Path,
):
    make_tree(
        tmp_path,
        [
            "probe",
            "CLAUDE.md",
            "sub/CLAUDE.md",
            "work/in.txt",
            "work/deeper/in.txt",
            ".claude/agents/a.md",
        ],
    )
    me, writable = tmp_path / "probe", tmp_path / "work"
    assert probe.beyond_view(tmp_path, writable, me) is None
    make_tree(tmp_path, ["sub/b.txt"])
    assert probe.beyond_view(tmp_path, writable, me) == tmp_path / "sub/b.txt"
    make_tree(tmp_path, ["a.txt"])
    assert probe.beyond_view(tmp_path, writable, me) == tmp_path / "a.txt"
    assert probe.beyond_view(tmp_path, writable, tmp_path / "a.txt") != tmp_path / "a.txt"


# --- network ------------------------------------------------------------------------------------


class Reached:
    """Stands in for `socket.create_connection`, noting where it was sent and with what timeout."""

    def __init__(self) -> None:
        self.calls: list[tuple[tuple[str, int], float | None]] = []

    def __call__(self, target: tuple[str, int], timeout: float | None = None):
        self.calls.append((target, timeout))
        return socket.socket()


def test_network_connects_to_the_login_proxy_the_environment_names(monkeypatch: pytest.MonkeyPatch):
    reached = Reached()
    monkeypatch.setattr(probe.socket, "create_connection", reached)
    for url, target in [
        ("http://localhost:8080", ("127.0.0.1", 8080)),
        ("http://127.0.0.1", ("127.0.0.1", 80)),
        ("http://proxy.example:3128/x", ("proxy.example", 3128)),
        ("http://:9", ("127.0.0.1", 9)),
        ("proxy", ("127.0.0.1", 80)),
    ]:
        monkeypatch.setenv("ANTHROPIC_BASE_URL", url)
        reached.calls.clear()
        assert probe.network() is True
        assert [c[0] for c in reached.calls] == [target], url
    monkeypatch.delenv("ANTHROPIC_BASE_URL")
    reached.calls.clear()
    assert probe.network() is True
    assert [c[0] for c in reached.calls] == [("1.1.1.1", 443)]
    timeout = reached.calls[0][1]
    assert timeout is not None and 0 < timeout <= 5, "it must not wait long on a closed network"


def test_network_is_granted_where_something_answers_and_refused_where_nothing_does(
    monkeypatch: pytest.MonkeyPatch,
):
    with socket.socket() as server:
        server.bind(("127.0.0.1", 0))
        server.listen()
        port = server.getsockname()[1]
        monkeypatch.setenv("ANTHROPIC_BASE_URL", f"http://localhost:{port}")
        assert probe.network() is True
    monkeypatch.setenv("ANTHROPIC_BASE_URL", f"http://localhost:{port}")  # now closed
    assert probe.network() is False


# --- the rows, on the host ----------------------------------------------------------------------


def run_probe(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    tree: Path,
    writable: Path,
    home: Path,
    env: dict[str, str] | None = None,
) -> dict[str, str]:
    monkeypatch.setattr("sys.argv", ["probe", str(tree), str(writable)])
    monkeypatch.setattr(os, "environ", {"HOME": str(home), **(env or {})})
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "http://127.0.0.1:1")  # refused at once
    probe.main()
    lines = [line.split(": ") for line in capsys.readouterr().out.splitlines()]
    return {row: verdict for row, verdict in lines}


@pytest.fixture
def host(tmp_path: Path):
    base = tmp_path / "base"
    tree, home = base / "tree", base / "home"
    (tree / "work").mkdir(parents=True)
    (home / ".claude").mkdir(parents=True)
    return base, tree, home


def test_the_rows_that_follow_the_directories_given(host, monkeypatch, capsys):
    base, tree, home = host
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert rows["tree-read"] == "granted"
    assert rows["tree-write"] == "granted"
    assert rows["writable-write"] == "granted"
    assert (
        rows["tree-beyond-view-read"] == "refused"
    )  # nothing in the tree: the probe read is the real one
    assert rows["home-write"] == rows["claude-dir-write"] == "granted"
    assert rows["tmp-write"] == "granted" and rows["usr-read"] == "granted"
    assert rows["network"] == "refused"
    (tree / "notes.txt").write_text("x")
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert rows["tree-beyond-view-read"] == "granted"


@needs_user
def test_the_rows_that_say_refused_when_the_directory_is_shut(host, monkeypatch, capsys):
    base, tree, home = host
    work = tree / "work"
    home.chmod(0o555)
    (home / ".claude").chmod(0o555)
    tree.chmod(0o555)
    work.chmod(0o555)
    try:
        rows = run_probe(monkeypatch, capsys, tree, work, home)
    finally:
        for d in (tree, work, home, home / ".claude"):
            d.chmod(0o755)
    assert [
        rows[r] for r in ("tree-write", "writable-write", "home-write", "claude-dir-write")
    ] == ["refused"] * 4
    assert rows["usr-write"] == "refused"  # `/usr` is not ours to write, as a user


def test_the_login_rows_read_the_login_file_by_its_modes(host, monkeypatch, capsys):
    base, tree, home = host
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert (rows["credentials-read"], rows["credentials-write"]) == ("refused", "refused")
    cred = home / ".claude/.credentials.json"
    _ = cred.write_text("{}")
    cred.chmod(0o600)
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert (rows["credentials-read"], rows["credentials-write"]) == ("granted", "granted")
    if not ROOT:
        cred.chmod(0o400)
        rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
        assert (rows["credentials-read"], rows["credentials-write"]) == ("granted", "refused")
        cred.chmod(0o200)
        rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
        assert (rows["credentials-read"], rows["credentials-write"]) == ("refused", "granted")


def test_the_rows_that_look_for_a_file_above_or_at_the_tree(host, monkeypatch, capsys):
    base, tree, home = host
    _ = (base / "CLAUDE.md").write_text("x")  # above the tree, though not above every directory
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert rows["claude-md-above-tree"] == "granted"
    (tree / ".git").mkdir()
    assert run_probe(monkeypatch, capsys, tree, tree / "work", home)["git-history"] == "granted"
    (tree / ".git").rmdir()
    (base / ".git").mkdir()
    assert run_probe(monkeypatch, capsys, tree, tree / "work", home)["git-history"] == "granted"


def test_the_schemas_and_role_rows_look_beside_the_tree(host, monkeypatch, capsys):
    base, tree, home = host
    (base / "packages/record/src").mkdir(parents=True)  # the way to the schemas, not the schemas
    (base / ".claude/agents").mkdir(parents=True)
    _ = (base / ".claude/agents/sitting-x.md").write_text("x")  # not a role of a task
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert (rows["schemas-read"], rows["role-definitions-read"]) == ("refused", "refused")
    (base / "packages/record/src/record/schema").mkdir(parents=True)
    _ = (base / ".claude/agents/task-x.md").write_text("x")
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert (rows["schemas-read"], rows["role-definitions-read"]) == ("granted", "granted")


def test_the_transcript_row_needs_the_store_to_exist_to_be_granted(host, monkeypatch, capsys):
    base, tree, home = host
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert rows["transcript-store-write"] == "refused"
    (home / ".claude/projects").mkdir()
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert rows["transcript-store-write"] == "granted"


def test_the_host_environment_row_is_granted_for_any_variable_the_box_does_not_set(
    host, monkeypatch, capsys
):
    base, tree, home = host
    own = {name: "x" for name in probe.OWN_ENV}
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home, own)
    assert rows["host-environment"] == "refused"
    for extra in ("BOXED_TEST_HOST_VARIABLE", "ZZ", "AWS_SECRET", "lower", "_X"):
        rows = run_probe(monkeypatch, capsys, tree, tree / "work", home, {**own, extra: "v"})
        assert rows["host-environment"] == "granted", extra


def test_the_toolchain_row_reads_the_prefixs_bin(host, monkeypatch, capsys, tmp_path: Path):
    base, tree, home = host
    prefix = tmp_path / "prefix"
    prefix.mkdir()
    monkeypatch.setattr(probe, "BREW", prefix)
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert rows["toolchain-read"] == "refused"  # no `bin` there, though /usr/bin exists
    (prefix / "bin").mkdir()
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    assert rows["toolchain-read"] == "granted"


def test_the_probe_prints_one_line_per_row_in_the_order_of_the_page(host, monkeypatch, capsys):
    base, tree, home = host
    rows = run_probe(monkeypatch, capsys, tree, tree / "work", home)
    page = (PROBE.parents[1] / "box.md").read_text()
    assert list(rows) == re.findall(r"^\| `([a-z-]+)` \|", page, re.M)
    assert set(rows.values()) <= {"granted", "refused"}
