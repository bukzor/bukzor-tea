"""basedpyright, by the root pyproject.toml, finds nothing to report in packages/.

The pre-commit hook names this file.
"""

import subprocess
import sys
from pathlib import Path


def test_basedpyright() -> None:
    checked = subprocess.run(
        [
            sys.executable,
            "-m",
            "basedpyright",
            "--project",
            str(Path(__file__).parent.parent),
        ],
        capture_output=True,
        text=True,
        check=False,  # its findings are the assertion's message
    )
    assert checked.returncode == 0, checked.stdout + checked.stderr
