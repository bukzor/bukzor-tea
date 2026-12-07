"""The world's clock, a source like any other: its readings are its events."""

from dataclasses import dataclass
from typing import NewType

Instant = NewType("Instant", int)  # a point in time, in whole ms


@dataclass(frozen=True)
class Time:
    """A reading of the world's clock: `now`, the instant it changed to."""

    now: Instant
