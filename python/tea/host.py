"""What every host offers: the program's start, the world's time, and reading
it.

Each arena's host offers its own events beside these (`browser.py`).
"""

from dataclasses import dataclass
from typing import NewType

from .machine import Source

Instant = NewType("Instant", int)  # a point in time, in whole ms


@dataclass(frozen=True)
class Started:
    """The program started. Its host gives it once, if the program holds it,
    before every other event but a dense source's readings.
    """


@dataclass(frozen=True)
class Time:
    """A reading of the world's clock, which is a dense source.

    A dense source has a reading just before every other event's turn. A host
    gives some of its readings, and may leave out the rest.
    """

    now: Instant


@dataclass(frozen=True)
class Read:
    """Cause the reading of the dense source `source` just before this turn,
    which its host gives at once.
    """

    source: Source
