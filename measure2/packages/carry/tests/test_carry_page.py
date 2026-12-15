"""The carry as a deliverable: every command on its try-it page gives the output the page
shows, as `test_record_demo.py` reruns the record's page, and its demo lints clean.

[!DRAFT] agent-authored 2026-12-15, unit 025 of the trust plan, vetoable.

`uv run ratchet` is run here as `ratchet`, a shim for `python -m carry.cli`: the carry's own
subcommand, without the driver.
"""

from __future__ import annotations

import shutil
import sys
from collections.abc import Sequence
from pathlib import Path

import pytest
from record_trees import commit_all
from test_record_demo import page_blocks, run_block

MEASURE2 = Path(__file__).parents[3]
PAGE = MEASURE2 / "deliverables" / "carry.md"
DEMO = Path("deliverables/carry/demo")

SETUP, BLOCKS = page_blocks(PAGE.read_text())


def workplace(path: Path, module: str = "carry.cli") -> Path:
    """A repository at `path` holding the demo as committed, and a `trash/` beside it; a
    `ratchet` that runs `module` is on the PATH of what `run_block` runs."""
    shutil.copytree(MEASURE2 / DEMO, path / DEMO)
    _ = commit_all(path, "the demo")
    (path / "trash").mkdir()
    shim = path / "bin" / "ratchet"
    shim.parent.mkdir()
    _ = shim.write_text(f'#!/bin/sh\nexec "{sys.executable}" -m {module} "$@"\n')
    shim.chmod(0o755)
    return path


def test_the_page_has_a_setup_and_at_least_six_cases():
    cases = [commands for commands, _ in BLOCKS if commands[:1] == ["fresh"]]
    assert SETUP and len(cases) >= 6


def test_the_demo_lints_clean(tmp_path: Path):
    path = workplace(tmp_path, "record.cli")
    assert run_block(path, "", [f"ratchet --root {DEMO} lint"]) == "[exit 0]"


@pytest.mark.parametrize("block", BLOCKS, ids=[" ; ".join(c)[:60] for c, _ in BLOCKS])
def test_a_block_of_the_page_gives_the_output_it_shows(
    tmp_path: Path, block: tuple[Sequence[str], str]
):
    commands, shown = block
    setup = SETUP.replace("uv run ratchet", "ratchet")
    assert run_block(workplace(tmp_path), setup, commands) == shown
