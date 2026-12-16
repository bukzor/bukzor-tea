"""The launch as a deliverable: every no-model command on its try-it page gives the output the
page shows, as `test_record_demo.py` reruns the record's page.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.

The blocks run in a throwaway directory that holds `bin/boxed` and `packages/` (links to
measure2's) and an empty `trash/`; `uv run X` is run as `X` from this environment; HOME is a
throwaway with a login that says only when it expires, as the box tests have it.
"""

from __future__ import annotations

import os
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path

import pytest
from test_boxed_launch import login
from test_boxed_launch import pytestmark as pytestmark  # skipped where there is no box
from test_record_demo import page_blocks

MEASURE2 = Path(__file__).parents[3]
PAGE = MEASURE2 / "deliverables" / "launch.md"
SETUP, BLOCKS = page_blocks(PAGE.read_text())


def workplace(path: Path) -> Path:
    (path / "bin").mkdir()
    (path / "bin/boxed").symlink_to(MEASURE2 / "bin/boxed")
    (path / "packages").symlink_to(MEASURE2 / "packages")
    (path / "trash").mkdir()
    login(path / "home", 10_000)
    return path


def run_block(path: Path, commands: Sequence[str]) -> str:
    """What the commands print together, then `[exit N]`, run from `path` after the setup."""
    script = "\n".join([SETUP, *(c.replace("uv run ", "") for c in commands)])
    env = {
        **{k: v for k, v in os.environ.items() if not k.startswith("BOXED_")},
        "HOME": str(path / "home"),
        "PATH": f"{Path(sys.executable).parent}{os.pathsep}{os.environ['PATH']}",
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_SYSTEM": "/dev/null",
        "GIT_AUTHOR_NAME": "demo",
        "GIT_AUTHOR_EMAIL": "demo@example.invalid",
        "GIT_COMMITTER_NAME": "demo",
        "GIT_COMMITTER_EMAIL": "demo@example.invalid",
    }
    done = subprocess.run(
        ["bash", "-c", script + '\necho "[exit $?]"'],
        cwd=path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    return (done.stdout + done.stderr).rstrip("\n")


def test_the_page_has_a_setup_and_its_blocks():
    assert SETUP and len(BLOCKS) >= 6


@pytest.mark.parametrize("block", BLOCKS, ids=[" ; ".join(c)[:60] for c, _ in BLOCKS])
def test_a_block_of_the_page_gives_the_output_it_shows(
    tmp_path: Path, block: tuple[Sequence[str], str]
):
    commands, shown = block
    assert run_block(workplace(tmp_path), commands) == shown
