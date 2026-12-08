from typing import Literal


def to_celsius(temperature: float, unit: Literal["C", "F", "K"]) -> float:
    if unit == "F":
        return (temperature - 32) * 5 / 9
    elif unit == "K":
        return temperature - 273.15
    else:
        return temperature


def to_kmh(wind: float, wind_unit: Literal["kmh", "mph", "ms"]) -> float:
    if wind_unit == "mph":
        return wind * 1.609
    elif wind_unit == "ms":
        return wind * 3.6
    else:
        return wind


def report(
    temperature: float,
    unit: Literal["C", "F", "K"],
    wind: float,
    wind_unit: Literal["kmh", "mph", "ms"],
) -> str:
    celsius = to_celsius(temperature, unit)
    kmh = to_kmh(wind, wind_unit)
    return f"{celsius:.0f}C, wind {kmh:.0f} km/h"
