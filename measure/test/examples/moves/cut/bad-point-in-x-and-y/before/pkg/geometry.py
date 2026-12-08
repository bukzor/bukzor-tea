from dataclasses import dataclass
from math import hypot


@dataclass(frozen=True)
class Point:
    x: float
    y: float


def norm(p: Point) -> float:
    return hypot(p.x, p.y)


def distance(a: Point, b: Point) -> float:
    return hypot(a.x - b.x, a.y - b.y)


def midpoint(a: Point, b: Point) -> Point:
    return Point((a.x + b.x) / 2, (a.y + b.y) / 2)


def scale(p: Point, k: float) -> Point:
    return Point(p.x * k, p.y * k)


def nearest(target: Point, points: list[Point]) -> Point:
    return min(points, key=lambda p: distance(target, p))
