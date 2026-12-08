def value() -> int:
    return 1


def x() -> int:
    return 2


def late() -> int:
    total = value()  # an UnboundLocalError: `value` is local here
    value = 3
    return total + value


class Holder:
    value = 5

    def method(self) -> int:
        return value()


def comprehension(xs: list[int]) -> list[int]:
    return [x for x in xs] + [x()]
