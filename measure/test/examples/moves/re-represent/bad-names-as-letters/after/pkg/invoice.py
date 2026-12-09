from dataclasses import dataclass


@dataclass(frozen=True)
class A:
    a: str
    b: int
    c: int


@dataclass(frozen=True)
class B:
    a: str
    b: tuple[A, ...]
    c: int


def f(x: A) -> int:
    return x.b * x.c


def g(x: B) -> int:
    return sum(f(y) for y in x.b)


def h(x: B) -> int:
    return g(x) * x.c // 100


def k(x: int) -> int:
    return x * 8 // 100


def m(x: B) -> int:
    y = g(x) - h(x)
    return y + k(y)


def n(x: B) -> str:
    y = len(x.b)
    z = m(x)
    if y == 0:
        return f"{x.a}: nothing owed"
    elif y == 1:
        return f"{x.a}: one line, {z} owed"
    else:
        return f"{x.a}: {y} lines, {z} owed"
