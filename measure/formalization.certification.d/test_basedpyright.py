"""basedpyright, by this project's pyproject.toml, finds nothing to report.

Outside `testpaths`, since recertify reads each collected test as a claim's;
the pre-commit hook names this file.
"""

import subprocess
import sys
from pathlib import Path


def test_basedpyright() -> None:
    checked = subprocess.run(
        [sys.executable, "-m", "basedpyright", "--project", str(Path(__file__).parent)],
        capture_output=True,
        text=True,
        check=False,  # its findings are the assertion's message
    )
    assert checked.returncode == 0, checked.stdout + checked.stderr
