from math import hypot


def area(width: float, height: float) -> float:
    return width * height


def perimeter(width: float, height: float) -> float:
    return 2 * (width + height)


def diagonal(width: float, height: float) -> float:
    return hypot(width, height)
