def discount(total: float, member: bool) -> float:
    rate = 0.0
    if total > 100:
        rate += 0.1
    if member:
        rate += 0.05
    return total * (1 - rate)


def items(count: int) -> str:
    return f"{count} item" if count == 1 else f"{count} items"
