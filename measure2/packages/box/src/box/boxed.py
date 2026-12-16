"""`bin/boxed`, the box a run is launched in, as a program calls it: where it is, what the
environment tells it to lend, where it keeps a run's transcripts, and how much is kept. `bin/boxed`
itself says what the box shows a run and why.

[!DRAFT] agent-authored 2026-12-16, unit 029, vetoable: the transcripts of every run are kept,
clean runs' too, and nothing here deletes one. How much there is, against how much there should
be, is `held`: a warning at twice, a stop at ten times (the owner's ruling, 2026-12-16)."""

from __future__ import annotations

import os
import re
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

MEASURE2 = Path(__file__).resolve().parents[4]
BOXED = MEASURE2 / "bin/boxed"
# The environment variables that tell `bin/boxed` what to lend: the copy of the view to bind
# at the tree's path, the git directory holding its givens, and the run whose transcripts the
# box keeps.
COPY, GIT, RUN = "BOXED_COPY", "BOXED_GIT", "BOXED_RUN"

# What one run's transcripts take, at most, as the allowance `held` is judged by. Measured
# 2026-12-16 (unit 029, report in `process-trust.kb/2026-12-16-029-transcripts-are-kept.md`):
# of 36 run directories, 35 hold one session file of 71-103 KB (median 80 KB), in a directory
# of its own beside the run's: 3 entries, a file or a directory being one. Each was billed
# $0.018 to $0.055, and stored 1.5 to 4.1 MB a dollar (median 2.7). The most a `cases` run may
# spend is $1 (`cases.LIMIT`), and a longer run stores less a dollar (a transcript grows with
# its turns, its bill with the context each turn rereads). So bytes: the dearest measured, 4.1
# MB a dollar, x $1, as 4 MiB. Entries: the 3 measured, twice over, for a second session or a
# tool-result file. A run past either is not a run as measured; `WARN_AT` times the sum over
# the runs on record says so.
PER_RUN_BYTES = 4 * 1024 * 1024
PER_RUN_ENTRIES = 6
# How many times the expected size is a warning, and a stop (the owner's, 2026-12-16).
WARN_AT, STOP_AT = 2, 10


def home() -> Path:
    """The directory every run's transcripts are kept under: `$BOXED_TRANSCRIPTS`, else the
    gitignored `transcripts/` of measure2. Laid out `<tree>/<run>/`, as `transcripts` does."""
    return Path(os.environ.get("BOXED_TRANSCRIPTS") or MEASURE2 / "transcripts")


def name(text: str) -> str:
    """`text` as a directory name: each non-alphanumeric as `-`, as `bin/boxed` makes them."""
    return re.sub(r"[^A-Za-z0-9]", "-", text)


def store(root: Path) -> Path:
    """Where the transcripts of every run on the tree at `root` are kept."""
    return home() / name(str(root.resolve()))


def transcripts(root: Path, run: str) -> Path:
    """Where `bin/boxed` keeps the transcripts of run `run` on the tree at `root`."""
    return store(root) / name(run)


@dataclass(frozen=True)
class Held:
    """What the transcripts of `runs` runs take (`entries`, files and directories, and `size`
    in bytes), against what they are expected to take."""

    runs: int
    entries: int
    size: int

    @property
    def expected_entries(self) -> int:
        return max(self.runs, 1) * PER_RUN_ENTRIES

    @property
    def expected_size(self) -> int:
        return max(self.runs, 1) * PER_RUN_BYTES

    @property
    def times(self) -> float:
        """The larger of the two measures' ratios of actual to expected."""
        return max(self.entries / self.expected_entries, self.size / self.expected_size)

    @property
    def level(self) -> str:
        """`stop` at `STOP_AT` times the expected, `warn` at `WARN_AT` times, else `ok`."""
        return "stop" if self.times >= STOP_AT else "warn" if self.times >= WARN_AT else "ok"

    def fields(self) -> dict[str, int | float | str]:
        """The numbers, for a line of JSON."""
        return {
            "times": round(self.times, 1),
            "runs": self.runs,
            "entries": self.entries,
            "expected-entries": self.expected_entries,
            "bytes": self.size,
            "expected-bytes": self.expected_size,
        }

    def line(self) -> str:
        """The numbers in one line, for stderr."""
        mib = 1024 * 1024
        return (
            f"transcripts: {self.times:.1f}x the expected: {self.entries} files and directories"
            f" against {self.expected_entries} ({PER_RUN_ENTRIES} a run), {self.size / mib:.1f}"
            f" MiB against {self.expected_size / mib:.1f} ({PER_RUN_BYTES // mib} MiB a run),"
            f" for {self.runs} runs on record; warning at {WARN_AT}x, a stop at {STOP_AT}x,"
            " nothing is deleted"
        )


def held(stores: Iterable[Path], runs: int) -> Held:
    """What the directories `stores` hold, for `runs` runs on record: the one place that sets
    actual against expected. A tree is expected to hold at least one run's allowance."""
    entries = size = 0
    for found in stores:
        for top, dirs, files in os.walk(found):
            entries += len(dirs) + len(files)
            size += sum((Path(top) / f).lstat().st_size for f in files)
    return Held(runs, entries, size)


def warn(found: Held) -> Held:
    """`found`, after its line is printed on stderr if it is at `WARN_AT` times the expected or more."""
    if found.level != "ok":
        print(f"{found.level}: {found.line()}", file=sys.stderr)
    return found
