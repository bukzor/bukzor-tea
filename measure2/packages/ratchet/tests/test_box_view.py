"""The box's view, observed from inside by `deliverables/box/probe`, against the table of `deliverables/box.md`.

Each row is checked twice: the box against the page (a failure is a wrong
page), and the box against the ledger claim `RUN_VIEW` (a failure is a box
that does not yet do what the claim says; marked an expected failure).
"""

import importlib.machinery
import importlib.util
import os
import re
import shutil
import subprocess
from pathlib import Path
from types import ModuleType

import pytest

MEASURE2 = Path(__file__).resolve().parents[3]
PAGE = MEASURE2 / "deliverables/box.md"
PROBE = MEASURE2 / "deliverables/box/probe"
BOXED = MEASURE2 / "bin/boxed"
CREDENTIALS = Path.home() / ".claude/.credentials.json"

# A row where the ledger claim says one thing and `bin/boxed` does another:
# the reason, for the expected failure. Taken from the table by hand.
LEDGER_BREAKS = {
    "tree-beyond-view-read": "the box binds the whole tree; only the driver's BOXED_COPY makes a view",
    "home-write": "the claim says a private home is writable; the box makes home read-only but ~/.claude",
}


def table() -> dict[str, tuple[str, str]]:
    """Row -> (box, ledger), from the page."""
    rows = re.findall(
        r"^\| `([a-z-]+)` \|.*\| ([a-z -]+) \| ([a-z -]+) \|$", PAGE.read_text(), re.M
    )
    return {row: (box.strip(), ledger.strip()) for row, box, ledger in rows}


def load_probe() -> ModuleType:
    loader = importlib.machinery.SourceFileLoader("box_probe", str(PROBE))
    spec = importlib.util.spec_from_loader("box_probe", loader)
    assert spec
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def observed(tmp_path_factory: pytest.TempPathFactory) -> dict[str, str]:
    if shutil.which("bwrap") is None:
        pytest.skip("bwrap is not installed, so there is no box to observe")
    if not CREDENTIALS.exists():
        pytest.skip(f"{CREDENTIALS} is absent: the box refuses to launch without a login")
    root = tmp_path_factory.mktemp("box") / "tree"
    (root / "work").mkdir(parents=True)
    (root / "notes.txt").write_text("a file of the tree outside its writable directory\n")
    shutil.copy(PROBE, root / "probe")
    subprocess.run(
        ["git", "init", "-q", str(root.parent)], check=True
    )  # boxed wants a repository above the tree
    env = {**os.environ, "BOXED_TEST_HOST_VARIABLE": "x"}
    done = subprocess.run(
        [str(BOXED), ".", "work", "--", "./probe", ".", "work"],
        cwd=root, env=env, capture_output=True, text=True, timeout=60,
    )  # fmt: skip
    if "login expires" in done.stderr:
        pytest.skip("the login file expires within 15 minutes; run claude outside once")
    assert done.returncode == 0, done.stderr
    lines = [line.split(": ") for line in done.stdout.splitlines()]
    return {row: verdict for row, verdict in lines}


def test_the_probe_prints_exactly_the_rows_of_the_table(observed: dict[str, str]):
    assert list(observed) == list(table())


@pytest.mark.parametrize("row", list(table()))
def test_the_page_says_what_the_box_does(row: str, observed: dict[str, str]):
    box, _ = table()[row]
    if box == "as host":
        box = "granted" if load_probe().network() else "refused"
    assert observed[row] == box


@pytest.mark.parametrize(
    "row",
    [
        (
            pytest.param(r, marks=pytest.mark.xfail(strict=True, reason=LEDGER_BREAKS[r]))
            if r in LEDGER_BREAKS
            else r
        )
        for r, (_, ledger) in table().items()
        if ledger != "-"
    ],
)
def test_the_box_does_what_the_ledger_claim_says(row: str, observed: dict[str, str]):
    assert observed[row] == table()[row][1]


def test_the_ledger_breaks_named_here_are_the_page_rows_where_box_and_ledger_differ():
    differ = {r for r, (box, ledger) in table().items() if ledger not in ("-", box)}
    assert differ == set(LEDGER_BREAKS)
