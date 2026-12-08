from typing import Literal

type Light = Literal["red", "yellow", "green"]


def advance(light: Light) -> Light:
    if light == "red":
        return "green"
    elif light == "green":
        return "yellow"
    else:
        return "red"


def may_go(light: Light) -> bool:
    return light == "green"


def describe(light: Light) -> str:
    if light == "red":
        return "stop"
    elif light == "yellow":
        return "slow down"
    else:
        return "go"
