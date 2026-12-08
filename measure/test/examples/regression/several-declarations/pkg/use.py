from .lib import LIMIT, Shape, helper


def part(shape: Shape) -> int:
    shape.size = LIMIT
    return helper() + shape.size
