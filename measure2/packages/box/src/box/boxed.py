"""`bin/boxed`, the box a run is launched in, as a program calls it: where it is, what the
environment tells it to lend, and where it keeps a run's transcripts. `bin/boxed` itself says
what the box shows a run and why."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

MEASURE2 = Path(__file__).resolve().parents[4]
BOXED = MEASURE2 / "bin/boxed"
# The environment variables that tell `bin/boxed` what to lend: the copy of the view to bind
# at the tree's path, the git directory holding its givens, and the run whose transcripts the
# box keeps.
COPY, GIT, RUN = "BOXED_COPY", "BOXED_GIT", "BOXED_RUN"


def transcripts(root: Path, run: str) -> Path:
    """Where `bin/boxed` keeps the transcripts of run `run` on the tree at `root`."""
    base = os.environ.get("BOXED_TRANSCRIPTS")
    if not base:
        top = subprocess.run(
            ["git", "-C", str(MEASURE2), "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=False,
        )
        base = str(
            (Path(top.stdout.strip()) if top.returncode == 0 else MEASURE2)
            / "trash/boxed-transcripts"
        )

    def name(text: str) -> str:
        return re.sub(r"[^A-Za-z0-9]", "-", text)

    return Path(base) / name(str(root.resolve())) / name(run)
