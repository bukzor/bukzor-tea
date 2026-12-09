def discount(total: float, member: bool) -> float:
    return total * (1 - 0.1 * (total > 100) - 0.05 * member)


def items(count: int) -> str:
    return f"{count} item" + "s" * (count != 1)
