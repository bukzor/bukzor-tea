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
    """The program started. Its host gives it once, first, if the program holds
    it.
    """


@dataclass(frozen=True)
class Time:
    """A reading of the world's clock, a dense source: it has a reading at every
    moment, and a host gives some of them, as when it is caused `Read(Time)`.
    """

    now: Instant


@dataclass(frozen=True)
class Read:
    """Cause one reading of the dense source whose readings are `source`'s."""

    source: Source
