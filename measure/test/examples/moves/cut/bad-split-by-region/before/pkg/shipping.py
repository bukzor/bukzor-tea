from typing import Literal


def shipping(zone: Literal["domestic", "europe", "world"], weight_kg: float) -> float:
    if zone == "domestic":
        rate = 1.0
    elif zone == "europe":
        rate = 2.5
    else:
        rate = 4.0
    if weight_kg < 1:
        band = 3
    elif weight_kg < 5:
        band = 6
    elif weight_kg < 20:
        band = 12
    else:
        band = 30
    return rate * band
