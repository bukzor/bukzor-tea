from dataclasses import dataclass


@dataclass(frozen=True)
class Rect:
    width: float
    height: float

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


def describe(rect: Rect) -> str:
    return f"area {rect.area()}, perimeter {rect.perimeter()}"
