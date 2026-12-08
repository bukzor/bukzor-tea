from dataclasses import dataclass
from math import hypot


@dataclass(frozen=True)
class Point:
    x: float
    y: float


@dataclass(frozen=True)
class Vector:
    x: float
    y: float


def to_vector(p: Point) -> Vector:
    return Vector(p.x, p.y)


def to_point(v: Vector) -> Point:
    return Point(v.x, v.y)


def translate(p: Point, v: Vector) -> Point:
    return Point(p.x + v.x, p.y + v.y)


def displacement(start: Point, end: Point) -> Vector:
    return Vector(end.x - start.x, end.y - start.y)


def length(v: Vector) -> float:
    return hypot(v.x, v.y)


def distance(a: Point, b: Point) -> float:
    return length(displacement(a, b))


def centroid(points: list[Point]) -> Point:
    total = Point(0.0, 0.0)
    for p in points:
        total = translate(total, to_vector(p))
    mean = Vector(total.x / len(points), total.y / len(points))
    return to_point(mean)
