from typing import Literal


def report(
    temperature: float,
    unit: Literal["C", "F", "K"],
    wind: float,
    wind_unit: Literal["kmh", "mph", "ms"],
) -> str:
    if unit == "F":
        celsius = (temperature - 32) * 5 / 9
    elif unit == "K":
        celsius = temperature - 273.15
    else:
        celsius = temperature
    if wind_unit == "mph":
        kmh = wind * 1.609
    elif wind_unit == "ms":
        kmh = wind * 3.6
    else:
        kmh = wind
    return f"{celsius:.0f}C, wind {kmh:.0f} km/h"
