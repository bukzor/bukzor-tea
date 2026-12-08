from dataclasses import dataclass
from functools import reduce


@dataclass(frozen=True)
class Line:
    price: int
    quantity: int


def add(a: int, b: int) -> int:
    return a + b


def subtotal(line: Line) -> int:
    return line.price * line.quantity


def total(lines: list[Line]) -> int:
    return reduce(add, [subtotal(line) for line in lines], 0)


def with_shipping(lines: list[Line], shipping: int) -> int:
    return add(total(lines), shipping)
