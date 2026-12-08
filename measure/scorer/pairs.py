"""The labelled pairs: two revisions of a package, and the simpler one."""

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, cast

PAIRS_FILE = Path(__file__).parent.parent / "pairs.tsv"

type Side = Literal["before", "after"]
type Status = Literal["open", "agrees", "defect", "question"]

SIDES: tuple[Side, ...] = ("before", "after")
STATUSES: tuple[Status, ...] = ("open", "agrees", "defect", "question")


@dataclass(frozen=True)
class Pair:
    """Two revisions of the package at `path`, and the owner's judgment of them.

    `before` and `after` are full commit SHAs. `simpler` names the one the
    owner judged simpler. `words` quotes the owner, and `recorded_in` says
    where those words are on record. `status` is `open` until calibration
    rules it: `agrees` (the scorer ranks it as the owner did), `defect` (of the
    scorer) or `question` (for the owner). `note` says how the revisions were
    chosen.
    """

    id: str
    before: str
    after: str
    path: str
    simpler: Side
    words: str
    recorded_in: str
    status: Status
    note: str

    @property
    def simpler_revision(self) -> str:
        return self.before if self.simpler == "before" else self.after

    @property
    def other_revision(self) -> str:
        return self.after if self.simpler == "before" else self.before


def load_pairs(file: Path = PAIRS_FILE) -> tuple[Pair, ...]:
    """Read the pairs from a TSV with a header row; quotes are literal."""
    with file.open(newline="") as lines:
        rows = csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE)
        return tuple(Pair(**cast("dict[str, str]", row)) for row in rows)  # pyright: ignore[reportArgumentType]
