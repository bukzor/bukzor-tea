"""Expected to fail: shows where pyright and mypy disagree. See README."""

from dataclasses import dataclass
from typing import Protocol, reveal_type


class CtorA[R, M](Protocol):
    def mro(self) -> list[type]: ...
    def __call__(self, value: R, /) -> M: ...


class CtorB[R, M](Protocol):
    def __subclasses__(self) -> list[type]: ...
    def __call__(self, value: R, /) -> M: ...


class CtorC[R, M](Protocol):
    __bases__: tuple[type, ...]

    def __call__(self, value: R, /) -> M: ...


@dataclass(frozen=True)
class Stepped:
    value: int


def a[R, M](ctor: CtorA[R, M], value: R) -> M:
    return ctor(value)


def b[R, M](ctor: CtorB[R, M], value: R) -> M:
    return ctor(value)


def c[R, M](ctor: CtorC[R, M], value: R) -> M:
    return ctor(value)


def f(n: int) -> Stepped:
    return Stepped(n)


reveal_type(a(Stepped, 3))
reveal_type(b(Stepped, 3))
reveal_type(c(Stepped, 3))
a(f, 3)
b(f, 3)
c(f, 3)
a(Stepped, "x")
