from dataclasses import dataclass


@dataclass(frozen=True)
class Light:
    red: bool
    yellow: bool
    green: bool

    def __post_init__(self) -> None:
        assert self.red + self.yellow + self.green == 1, self


def stop(light: Light) -> bool:
    return light.red


def go(light: Light) -> bool:
    return light.green


def caution(light: Light) -> bool:
    return light.yellow


def describe(light: Light) -> str:
    if go(light):
        return "go"
    elif caution(light):
        return "slow down"
    else:
        return "stop"
