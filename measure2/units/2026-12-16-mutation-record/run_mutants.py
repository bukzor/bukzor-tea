"""Apply each mutant in mutants.py alone, run the record's tests with -x, restore the file.

Writes results.tsv beside this script: id, status, first failing test, claim note.

Each run gets its own bytecode prefix (PYTHONPYCACHEPREFIX), so no compiled code from an
earlier mutant can be read for a later one. The unmutated suite must pass first, or nothing runs.
"""

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MEASURE2 = HERE.parents[1]
PYTHON = str(MEASURE2 / ".venv/bin/python")
sys.path.insert(0, str(HERE))
from mutants import MUTANTS  # noqa: E402

out = HERE / os.environ.get("RESULTS", "results.tsv")
# PRE_HOLES=1: the suite as it was before this pass added its tests (the new file left out).
EXTRA = ["--ignore=packages/record/tests/test_record_mutation_holes.py"] if os.environ.get("PRE_HOLES") else []
PREFIX_ROOT = Path("/var/tmp/mutation-record-pyc")


def suite(tag: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONPYCACHEPREFIX": str(PREFIX_ROOT / tag)}
    return subprocess.run(
        [PYTHON, "-m", "pytest", "packages/record", "-q", "-x", "-rf", "-p", "no:cacheprovider", *EXTRA],
        cwd=MEASURE2,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )


baseline = suite("baseline")
if baseline.returncode != 0:
    sys.exit("unmutated suite is not green; nothing run\n" + baseline.stdout[-800:])

only = set(sys.argv[1:])
with out.open("a") as log:
    if not only:
        log.write("BASELINE\tgreen\t-\tunmutated suite passes, fresh bytecode prefix\n")
    for mid, file, old, new, note in MUTANTS:
        if only and mid not in only:
            continue
        path = MEASURE2 / file
        text = path.read_text()
        count = text.count(old)
        if count != 1:
            log.write(f"{mid}\tBAD-MATCH({count})\t-\t{note}\n")
            log.flush()
            continue
        try:
            path.write_text(text.replace(old, new))
            run = suite(mid)
            failed = [l for l in run.stdout.splitlines() if l.startswith("FAILED")]
            if run.returncode == 0:
                status, first = "SURVIVED", "-"
            else:
                status = "KILLED"
                tail = run.stdout.strip().splitlines()[-1:]
                first = failed[0][:200] if failed else f"rc={run.returncode}: " + " | ".join(tail)
        finally:
            subprocess.run(["git", "checkout", "--", file], cwd=MEASURE2, check=True)
        log.write(f"{mid}\t{status}\t{first}\t{note}\n")
        log.flush()
