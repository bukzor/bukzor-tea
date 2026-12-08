from typing import Literal

type Light = Literal["red", "yellow", "green"]


def stop(light: Light) -> bool:
    return light == "red"


def go(light: Light) -> bool:
    return light == "green"


def caution(light: Light) -> bool:
    return light == "yellow"


def describe(light: Light) -> str:
    if go(light):
        return "go"
    elif caution(light):
        return "slow down"
    else:
        return "stop"
