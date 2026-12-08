class Größe:
    pass


def helper() -> int:
    return 1


def part() -> int:
    label = "😀 é 😀"; size = Größe(); bad: str = helper()
    return len(label) + helper() if size else 0
