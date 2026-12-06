"""What every host offers: the world's time, and reading it.

Each arena's host offers its own events beside these (`browser.py`).
"""

from dataclasses import dataclass
from typing import NewType

Instant = NewType("Instant", int)  # a point in time, in whole ms


@dataclass(frozen=True)
class Time:
    """A reading of the world's clock, a dense source: there is one only when it
    is read, by `Read(Time)`.
    """

    now: Instant


@dataclass(frozen=True)
class Read:
    """Cause one reading of the dense source whose readings are `source`'s."""

    source: type[object]
