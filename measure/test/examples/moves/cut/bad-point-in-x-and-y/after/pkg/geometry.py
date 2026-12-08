from dataclasses import dataclass
from math import hypot


@dataclass(frozen=True)
class X:
    value: float


@dataclass(frozen=True)
class Y:
    value: float


# Each x and y passed together must come from the same point.


def norm(x: X, y: Y) -> float:
    return hypot(x.value, y.value)


def distance(ax: X, ay: Y, bx: X, by: Y) -> float:
    return hypot(ax.value - bx.value, ay.value - by.value)


def midpoint(ax: X, ay: Y, bx: X, by: Y) -> tuple[X, Y]:
    return X((ax.value + bx.value) / 2), Y((ay.value + by.value) / 2)


def scale(x: X, y: Y, k: float) -> tuple[X, Y]:
    return X(x.value * k), Y(y.value * k)


def nearest(tx: X, ty: Y, points: list[tuple[X, Y]]) -> tuple[X, Y]:
    return min(points, key=lambda p: distance(tx, ty, p[0], p[1]))
