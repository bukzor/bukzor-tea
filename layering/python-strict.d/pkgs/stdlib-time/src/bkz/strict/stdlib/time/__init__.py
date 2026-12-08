"""A wrapper: strict, but for the one standard-library module it strictifies."""

import os  # VIOLATION: not this wrapper's module
import time as _time
from dataclasses import dataclass


@dataclass(frozen=True)
class Now:
    """A request for the time."""


def seconds_per_day() -> int:
    return 86400


def struct(t: float) -> _time.struct_time:
    return _time.gmtime(t)
