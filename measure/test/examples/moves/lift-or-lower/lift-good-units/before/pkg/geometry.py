from math import hypot
from typing import Literal

type Unit = Literal["mm", "in"]


def to_mm(length: float, unit: Unit) -> float:
    if unit == "in":
        return length * 25.4
    else:
        return length


def area(width: float, height: float, unit: Unit) -> float:
    return to_mm(width, unit) * to_mm(height, unit)


def perimeter(width: float, height: float, unit: Unit) -> float:
    return 2 * (to_mm(width, unit) + to_mm(height, unit))


def diagonal(width: float, height: float, unit: Unit) -> float:
    return hypot(to_mm(width, unit), to_mm(height, unit))
