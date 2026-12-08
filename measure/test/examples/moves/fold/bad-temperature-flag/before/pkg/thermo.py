from dataclasses import dataclass


@dataclass(frozen=True)
class Celsius:
    degrees: float


@dataclass(frozen=True)
class Fahrenheit:
    degrees: float


def to_celsius(t: Fahrenheit) -> Celsius:
    return Celsius((t.degrees - 32) * 5 / 9)


def boils(t: Celsius) -> bool:
    return t.degrees >= 100


def freezes(t: Celsius) -> bool:
    return t.degrees <= 0


def label_celsius(t: Celsius) -> str:
    return f"{t.degrees:.0f} C"


def label_fahrenheit(t: Fahrenheit) -> str:
    return f"{t.degrees:.0f} F"
