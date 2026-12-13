"""A firing as five steps, each starting where the one before ended."""

from dataclasses import dataclass

from .clay import maturity_celsius
from .loads import Load

ROOM_CELSIUS = 20
CANDLE_CELSIUS = 90
BISQUE_CELSIUS = 600
COOLED_CELSIUS = 1000
THICK_MM = 10
HEAVY_GRAMS = 20_000


@dataclass(frozen=True)
class Segment:
    name: str
    celsius: int
    minutes: int


def ramp_minutes(start: int, end: int, celsius_per_hour: int) -> int:
    """Minutes to move between two temperatures, rounded up."""
    return -(-abs(end - start) * 60 // celsius_per_hour)


def candle(load: Load) -> Segment:
    """Dry the load at a low heat; thick pieces hold water longer."""
    if load.thickest_mm > THICK_MM:
        return Segment("candle", CANDLE_CELSIUS, 120)
    else:
        return Segment("candle", CANDLE_CELSIUS, 60)


def bisque(before: Segment, load: Load) -> Segment:
    """Climb through the water smoke and the quartz change; a heavy load climbs slower."""
    if load.grams > HEAVY_GRAMS:
        rate = 100
    else:
        rate = 150
    return Segment(
        "bisque", BISQUE_CELSIUS, ramp_minutes(before.celsius, BISQUE_CELSIUS, rate)
    )


def top(before: Segment, load: Load) -> Segment:
    """Climb to the hottest body's maturity; glaze needs a gentler climb."""
    target = maturity_celsius(load.hottest)
    if load.glazed:
        rate = 150
    else:
        rate = 200
    return Segment("top", target, ramp_minutes(before.celsius, target, rate))


def soak(before: Segment, load: Load) -> Segment:
    """Hold at the top, so thick walls heat through."""
    if load.thickest_mm > THICK_MM:
        return Segment("soak", before.celsius, 20)
    else:
        return Segment("soak", before.celsius, 10)


def cool(before: Segment, load: Load) -> Segment:
    """Come down to 1000 C under control; glaze needs a slower fall to clear."""
    if load.glazed:
        rate = 150
    else:
        rate = 300
    return Segment(
        "cool", COOLED_CELSIUS, ramp_minutes(before.celsius, COOLED_CELSIUS, rate)
    )


def firing(load: Load) -> list[Segment]:
    """The load's firing, step by step."""
    first = candle(load)
    second = bisque(first, load)
    third = top(second, load)
    fourth = soak(third, load)
    return [first, second, third, fourth, cool(fourth, load)]
