def round_price(amount: float, mode: str) -> float:
    if mode == "up":
        return float(int(amount) + 1)
    if mode == "down":
        return float(int(amount))
    raise ValueError(mode)


def both(high: float, low: float) -> tuple[float, float]:
    return round_price(high, "up"), round_price(low, "down")
