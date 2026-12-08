from collections.abc import Callable
from dataclasses import dataclass
from functools import reduce

type Operation = Callable[[int, int], int]

OPERATIONS: dict[str, Operation] = {}


def register(name: str) -> Callable[[Operation], Operation]:
    def put(operation: Operation) -> Operation:
        OPERATIONS[name] = operation
        return operation

    return put


@register("add")
def _add(a: int, b: int) -> int:
    return a + b


def apply(name: str, a: int, b: int) -> int:
    return OPERATIONS[name](a, b)


@dataclass(frozen=True)
class Line:
    price: int
    quantity: int


def subtotal(line: Line) -> int:
    return line.price * line.quantity


def total(lines: list[Line]) -> int:
    return reduce(lambda a, b: apply("add", a, b), [subtotal(line) for line in lines], 0)


def with_shipping(lines: list[Line], shipping: int) -> int:
    return apply("add", total(lines), shipping)
