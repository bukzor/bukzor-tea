"""A strict layer that declares bkz.strict.stdlib.time. No violations."""

from bkz.strict.stdlib.time import Now, seconds_per_day, struct


def ask() -> Now:
    return Now()


def day() -> int:
    return seconds_per_day()


def year(t: float) -> int:
    return struct(t).tm_year  # a type from `time`, seen through the wrapper
