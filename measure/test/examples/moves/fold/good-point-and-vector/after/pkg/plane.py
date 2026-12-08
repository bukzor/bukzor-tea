from dataclasses import dataclass
from math import hypot


@dataclass(frozen=True)
class Vec2:
    x: float
    y: float


def translate(p: Vec2, v: Vec2) -> Vec2:
    return Vec2(p.x + v.x, p.y + v.y)


def displacement(start: Vec2, end: Vec2) -> Vec2:
    return Vec2(end.x - start.x, end.y - start.y)


def length(v: Vec2) -> float:
    return hypot(v.x, v.y)


def distance(a: Vec2, b: Vec2) -> float:
    return length(displacement(a, b))


def centroid(points: list[Vec2]) -> Vec2:
    total = Vec2(0.0, 0.0)
    for p in points:
        total = translate(total, p)
    return Vec2(total.x / len(points), total.y / len(points))
