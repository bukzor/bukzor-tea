import no_such_module_anywhere

from .other import missing_name, present


def returns_wrong() -> int:
    return "x"


def calls_wrong(x: int) -> None:
    calls_wrong("a")
    calls_wrong()


def optional(x: str | None) -> str:
    return x.upper()


def possibly_unbound(a: bool) -> int:
    if a:
        y = 1
    return y


def undefined() -> int:
    return nope


def unreachable() -> int:
    return present()
    print(no_such_module_anywhere, missing_name)


def unused() -> None:
    import os
    x = 1
