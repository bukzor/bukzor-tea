"""Writes trash/mut/NAME/ with one guard removed and runs pytest there."""

import shutil
import subprocess
from pathlib import Path

MUTANTS = {
    "no-fail-stop": (
        "tea.py",
        "            self.stop()\n            raise\n",
        "            raise\n",
    ),
    "no-exit-raise": ("tea.py", "            raise self.error\n", "            pass\n"),
    "no-done-flag": (
        "tea.py",
        "            if done:  # a handler replies at most once\n",
        "            if False:\n",
    ),
    "no-device-destroy": (
        "adapters.py",
        "                device.destroyed = True\n\n        gpu",
        "                pass\n\n        gpu",
    ),
    "no-late-device": (
        "adapters.py",
        "                device.destroyed = True\n                return\n",
        "                return\n",
    ),
    "no-dropped-row-guard": (
        "declared.py",
        "                return model, NONE\n",
        "                pass\n",
    ),
    "no-normalize": (
        "declared.py",
        "    nodes = [n for n in nodes if n != NONE]\n",
        "",
    ),
}
root = Path(__file__).parent
for name, (f, old, new) in MUTANTS.items():
    d = root / "trash" / "mut" / name
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    for p in root.glob("*.py"):
        shutil.copy(p, d)
    src = (d / f).read_text()
    assert src.count(old) == 1, (name, src.count(old))
    (d / f).write_text(src.replace(old, new))
    r = subprocess.run(
        [
            "uv",
            "run",
            "--project",
            str(root),
            "pytest",
            "-q",
            "-p",
            "no:cacheprovider",
            str(d),
        ],
        capture_output=True,
        text=True,
        cwd=d,
    )
    print(name, r.stdout.strip().splitlines()[-1])
