from dataclasses import dataclass
from typing import Literal

type Colour = Literal["red", "yellow", "green"]

COLOURS: tuple[Colour, Colour, Colour] = ("red", "yellow", "green")


@dataclass(frozen=True)
class Light:
    red: bool
    yellow: bool
    green: bool


def colour(light: Light) -> Colour:
    """The one colour lit: the only statement that exactly one is."""
    lit: list[Colour] = [c for c, on in zip(COLOURS, (light.red, light.yellow, light.green)) if on]
    (only,) = lit
    return only


def stop(light: Light) -> bool:
    return colour(light) == "red"


def go(light: Light) -> bool:
    return colour(light) == "green"


def caution(light: Light) -> bool:
    return colour(light) == "yellow"


def describe(light: Light) -> str:
    if go(light):
        return "go"
    elif caution(light):
        return "slow down"
    else:
        return "stop"
