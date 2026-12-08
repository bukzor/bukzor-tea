import sys

LIMIT = 1
LIMIT = 2

if sys.version_info >= (3, 14):

    def helper() -> int:
        return LIMIT

else:

    def helper() -> int:
        return -LIMIT


class Shape:
    def __init__(self) -> None:
        self._size = 0

    @property
    def size(self) -> int:
        return self._size

    @size.setter
    def size(self, value: int) -> None:
        self._size = value
