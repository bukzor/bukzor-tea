import math


def round_price(amount: float, mode: str) -> float:
    if mode == "up":
        return math.ceil(amount * 100) / 100
    if mode == "down":
        return math.floor(amount * 100) / 100
    raise ValueError(f"unknown rounding mode: {mode}")


def quote(amount: float) -> float:
    return round_price(amount, "up")
