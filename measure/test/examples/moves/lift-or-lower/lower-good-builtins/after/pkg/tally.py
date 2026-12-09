def total(amounts: list[int]) -> int:
    return sum(amounts)


def largest(amounts: list[int]) -> int | None:
    return max(amounts, default=None)


def joined(names: list[str]) -> str:
    return ", ".join(names)
