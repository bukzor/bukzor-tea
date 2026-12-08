from dataclasses import dataclass


@dataclass(frozen=True)
class Light:
    red: bool
    yellow: bool
    green: bool

    def __post_init__(self) -> None:
        assert self.red + self.yellow + self.green == 1, self


RED = Light(red=True, yellow=False, green=False)
YELLOW = Light(red=False, yellow=True, green=False)
GREEN = Light(red=False, yellow=False, green=True)


def advance(light: Light) -> Light:
    if light.red:
        return GREEN
    elif light.green:
        return YELLOW
    else:
        return RED


def may_go(light: Light) -> bool:
    return light.green


def describe(light: Light) -> str:
    if light.red:
        return "stop"
    elif light.yellow:
        return "slow down"
    else:
        return "go"
