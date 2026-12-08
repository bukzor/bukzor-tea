from contextlib import suppress


def by_try(a: bool) -> None:
    try:
        raise KeyError(a)
    except KeyError:
        pass
    if a:
        print("a")


def by_suppress(a: bool) -> None:
    with suppress(KeyError):
        raise KeyError(a)
    if a:
        print("a")


def plain(a: bool) -> None:
    if a:
        print("a")
