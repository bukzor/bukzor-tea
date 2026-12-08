from dataclasses import dataclass


@dataclass(frozen=True)
class Temperature:
    degrees: float
    fahrenheit: bool


def to_celsius(t: Temperature) -> Temperature:
    return Temperature((t.degrees - 32) * 5 / 9, False) if t.fahrenheit else t


def boils(t: Temperature) -> bool:
    return t.degrees >= 212 if t.fahrenheit else t.degrees >= 100


def freezes(t: Temperature) -> bool:
    return t.degrees <= 32 if t.fahrenheit else t.degrees <= 0


def label(t: Temperature) -> str:
    unit = "F" if t.fahrenheit else "C"
    return f"{t.degrees:.0f} {unit}"
