import math
from typing import Literal


def round_price(amount: float, mode: Literal["up", "down"]) -> float:
    if mode == "up":
        return math.ceil(amount * 100) / 100
    return math.floor(amount * 100) / 100


def quote(amount: float) -> float:
    return round_price(amount, "up")
