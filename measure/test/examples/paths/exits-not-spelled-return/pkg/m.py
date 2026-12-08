import sys


def by_raise(a: int) -> None:
    if a > 1:
        print("big")
    if not a:
        raise ValueError(a)
    if a > 2:
        print("bigger")


def by_assert(a: int) -> None:
    if a > 1:
        print("big")
    assert a
    if a > 2:
        print("bigger")


def by_exit_call(a: int) -> None:
    if a > 1:
        print("big")
    if not a:
        sys.exit(1)
    if a > 2:
        print("bigger")
