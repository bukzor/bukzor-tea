from dataclasses import dataclass


@dataclass(frozen=True)
class Rect:
    width: float
    height: float


def area(rect: Rect) -> float:
    return rect.width * rect.height


def perimeter(rect: Rect) -> float:
    return 2 * (rect.width + rect.height)


def describe(rect: Rect) -> str:
    return f"area {area(rect)}, perimeter {perimeter(rect)}"
