import sys
from typing import overload


class Outer:
    class Inner:
        def method(self) -> int:
            return 1


if sys.version_info >= (3, 14):

    def conditional() -> int:
        return 1

else:

    def conditional() -> int:
        return 2


def made(a: bool) -> object:
    class Local:
        def method(self) -> int:
            return 1 if a else 2

    return Local()


class Shape:
    def __init__(self) -> None:
        self._size = 0

    @property
    def size(self) -> int:
        return self._size

    @size.setter
    def size(self, value: int) -> None:
        self._size = value if value > 0 else 0


@overload
def parse(x: int) -> int: ...
@overload
def parse(x: str) -> str: ...
def parse(x: int | str) -> int | str:
    return x


if len(sys.argv) > 1:
    MODE = "a" if sys.argv[1] else "b"
else:
    MODE = "c"


class Configured:
    if MODE == "a":
        LIMIT = 1
    else:
        LIMIT = 2
