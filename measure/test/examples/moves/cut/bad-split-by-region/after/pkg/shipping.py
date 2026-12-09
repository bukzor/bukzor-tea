from typing import Literal


def domestic(weight_kg: float) -> float:
    if weight_kg < 1:
        return 3.0
    if weight_kg < 5:
        return 6.0
    if weight_kg < 20:
        return 12.0
    return 30.0


def europe(weight_kg: float) -> float:
    if weight_kg < 1:
        return 7.5
    if weight_kg < 5:
        return 15.0
    if weight_kg < 20:
        return 30.0
    return 75.0


def world(weight_kg: float) -> float:
    if weight_kg < 1:
        return 12.0
    if weight_kg < 5:
        return 24.0
    if weight_kg < 20:
        return 48.0
    return 120.0


def shipping(zone: Literal["domestic", "europe", "world"], weight_kg: float) -> float:
    if zone == "domestic":
        return domestic(weight_kg)
    if zone == "europe":
        return europe(weight_kg)
    return world(weight_kg)
