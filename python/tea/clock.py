"""The world's clock: its readings, `Time`, each at an `Instant`."""

from dataclasses import dataclass
from typing import NewType

Instant = NewType("Instant", int)  # a point in time, in whole ms


@dataclass(frozen=True)
class Time:
    """A reading of the world's clock, which is a dense source: one with a
    reading just before every other event's turn. Its host gives that one, and
    leaves out the rest.
    """

    now: Instant
