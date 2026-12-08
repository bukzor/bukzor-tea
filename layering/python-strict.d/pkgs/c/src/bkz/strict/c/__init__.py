"""A strict layer that declares only bkz.strict.a. Each function but `ok` is a violation."""

from bkz.strict.a import ask, day, year


def ok() -> int:
    return day() + year(0.0) + len(repr(ask()))


def direct_stdlib() -> float:
    import time  # VIOLATION: the standard library, directly

    return time.time()


def skip() -> object:
    from bkz.strict.stdlib.time import Now  # VIOLATION: `a` declares it; `c` does not

    return Now()


def third_party() -> object:
    import pytest  # VIOLATION: outside the namespace

    return pytest


def effect() -> None:
    print("hi")  # VIOLATION: an effectful builtin
