"""The record as a deliverable: its demo tree lints clean, every command and break on the
try-it page gives the output the page shows, and the code that reads a record imports
only what it does now.

[!DRAFT] agent-authored 2026-12-15, unit 019 of the trust plan, vetoable.

The page, `deliverables/record.md`, is run, not paraphrased. A `sh` block headed `# setup`
defines what every `console` block starts from. In a `console` block each line starting
`$ ` is a command, run in order by bash in a copy of the demo's repository, and the rest
is what they printed together (standard error too), ending in `[exit N]`, the status of
the last. `uv run ratchet` is run here as `ratchet`, the same program without `uv`.
"""

from __future__ import annotations

import ast
import os
import re
import shutil
import subprocess
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest
from record_trees import commit_all

MEASURE2 = Path(__file__).parents[3]
PAGE = MEASURE2 / "deliverables" / "record.md"
DEMO = Path("deliverables/record/demo")
SOURCE = Path(__file__).parents[1] / "src" / "record"
BLOCK = re.compile(r"^```(?P<kind>\w+)\n(?P<body>.*?)^```$", re.DOTALL | re.MULTILINE)

type Block = tuple[Sequence[str], str]  # its commands, and the output the page shows


def page_blocks(text: str) -> tuple[str, Sequence[Block]]:
    """The page's setup, and each console block as (commands, shown output)."""
    setup = ""
    blocks: list[Block] = []
    for match in BLOCK.finditer(text):
        lines = match["body"].splitlines()
        if match["kind"] == "sh" and lines[:1] == ["# setup"]:
            setup = match["body"]
        elif match["kind"] == "console":
            commands = [line[2:] for line in lines if line.startswith("$ ")]
            shown = [line for line in lines if not line.startswith("$ ")]
            blocks.append((commands, "\n".join(shown)))
    return setup, blocks


def workplace(path: Path) -> Path:
    """A repository at `path` holding the demo as committed, and a `trash/` beside it; a
    `ratchet` that runs this package's CLI is on the PATH of what `run_block` runs."""
    shutil.copytree(MEASURE2 / DEMO, path / DEMO)
    _ = commit_all(path, "the demo")
    (path / "trash").mkdir()
    shim = path / "bin" / "ratchet"
    shim.parent.mkdir()
    _ = shim.write_text(f'#!/bin/sh\nexec "{sys.executable}" -m record.cli "$@"\n')
    shim.chmod(0o755)
    return path


def run_block(path: Path, setup: str, commands: Sequence[str]) -> str:
    """What the commands print together, then `[exit N]`, run from `path` after `setup`."""
    script = "\n".join([setup, *(c.replace("uv run ratchet", "ratchet") for c in commands)])
    env = {
        **os.environ,
        "PATH": f"{path / 'bin'}{os.pathsep}{os.environ['PATH']}",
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


SETUP, BLOCKS = page_blocks(PAGE.read_text())


def test_the_page_has_a_setup_and_at_least_six_breaks():
    breaks = [commands for commands, _ in BLOCKS if commands[:1] == ["fresh"]]
    assert SETUP and len(breaks) >= 6


def test_the_demo_lints_clean(tmp_path: Path):
    shown = run_block(workplace(tmp_path), "", [f"ratchet --root {DEMO} lint"])
    assert shown == "[exit 0]"


@pytest.mark.parametrize("block", BLOCKS, ids=[" ; ".join(c)[:60] for c, _ in BLOCKS])
def test_a_block_of_the_page_gives_the_output_it_shows(tmp_path: Path, block: Block):
    commands, shown = block
    assert run_block(workplace(tmp_path), SETUP, commands) == shown


# The record stands alone: it imports no other package of ours, so nothing that launches a run
# or a case. Each module's imports of its siblings, as they are; a new one is a change to pin here.
READS: Mapping[str, frozenset[str]] = {
    "cli": frozenset({"derive", "git", "lint", "run_record", "schemas", "tree"}),
    "run_record": frozenset({"schemas", "tree"}),
    "schemas": frozenset(),
    "derive": frozenset({"tree", "schemas"}),
    "lint": frozenset({"git", "derive", "schemas", "tree"}),
    # tree.committed_files runs `git ls-tree` and `git cat-file` to read the tree at HEAD;
    # lint.given_problems runs `git cat-file -e` to resolve a {path, commit} given.
    "tree": frozenset({"git"}),
    "git": frozenset(),
    "isolated_git": frozenset(),  # the git a scratch repository is made with: no owner config
}
# The packages of this workspace that are not the record.
NOT_THE_RECORD = frozenset({"box", "carry", "drive", "ratchet", "tripwires"})


def sibling_imports(module: str) -> frozenset[str]:
    """The modules of this package that `module` imports, by any form of import."""
    found: set[str] = set()
    for node in ast.walk(ast.parse((SOURCE / f"{module}.py").read_text())):
        if isinstance(node, ast.ImportFrom) and node.level == 1:
            found.update([node.module] if node.module else [a.name for a in node.names])
        elif isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("record"):
            found.update(node.module.split(".")[1:2] or [a.name for a in node.names])
        elif isinstance(node, ast.Import):
            found.update(a.name.split(".")[1] for a in node.names if a.name.startswith("record."))
    return frozenset(found)


def package_imports(module: str) -> frozenset[str]:
    """The top-level packages that `module` imports absolutely, by any form of import."""
    found: set[str] = set()
    for node in ast.walk(ast.parse((SOURCE / f"{module}.py").read_text())):
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            found.add(node.module.split(".")[0])
        elif isinstance(node, ast.Import):
            found.update(a.name.split(".")[0] for a in node.names)
    return frozenset(found)


@pytest.mark.parametrize("module", sorted(READS))
def test_a_module_that_reads_the_record_imports_what_it_did(module: str):
    assert sibling_imports(module) == READS[module]


def test_every_module_of_the_record_is_pinned():
    assert sorted(p.stem for p in SOURCE.glob("*.py") if p.stem != "__init__") == sorted(READS)


def test_the_record_imports_no_other_package_of_ours():
    reached = {module: package_imports(module) & NOT_THE_RECORD for module in READS}
    assert reached == {module: frozenset() for module in READS}
