from dataclasses import dataclass


@dataclass(frozen=True)
class Light:
    """Exactly one of the three is lit."""

    red: bool
    yellow: bool
    green: bool


def stop(light: Light) -> bool:
    return light.red and not light.green


def go(light: Light) -> bool:
    return light.green and not (light.red or light.yellow)


def caution(light: Light) -> bool:
    return light.yellow and not light.red


def describe(light: Light) -> str:
    if go(light):
        return "go"
    elif caution(light):
        return "slow down"
    else:
        return "stop"
