def water(celsius: float) -> float:
    if celsius > 25:
        return 3.0
    else:
        return 1.5


def light(month: int) -> int:
    if month > 10:
        return 14
    elif month > 4:
        return 0
    else:
        return 6


def schedule(celsius: float, month: int) -> str:
    return f"{water(celsius)} L, {light(month)} h"
