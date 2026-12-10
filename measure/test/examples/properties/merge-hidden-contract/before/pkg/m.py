def round_price(amount: float, mode: str) -> float:
    if mode == "up":
        return float(int(amount) + 1)
    if mode == "down":
        return float(int(amount))
    raise ValueError(mode)


def quote(amount: float) -> float:
    return round_price(amount, "up")


def floor(amount: float) -> float:
    return round_price(amount, "down")
