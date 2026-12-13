"""A firing as five steps, each starting where the one before ended."""

from dataclasses import dataclass

from .clay import maturity_celsius
from .loads import Load


@dataclass(frozen=True)
class Segment:
    name: str
    celsius: int
    minutes: int


def firing(load: Load) -> list[Segment]:
    """The load's firing: candle, bisque, top, soak and cool, each from the
    temperature the one before reached. Ramps are rounded up to the minute."""
    if load.thickest_mm > 10:
        candle = Segment("candle", 90, 120)
    else:
        candle = Segment("candle", 90, 60)

    if load.grams > 20_000:
        rate = 100
    else:
        rate = 150
    bisque = Segment("bisque", 600, -(-(600 - candle.celsius) * 60 // rate))

    target = maturity_celsius(load.hottest)
    if load.glazed:
        rate = 150
    else:
        rate = 200
    top = Segment("top", target, -(-(target - bisque.celsius) * 60 // rate))

    if load.thickest_mm > 10:
        soak = Segment("soak", top.celsius, 20)
    else:
        soak = Segment("soak", top.celsius, 10)

    if load.glazed:
        rate = 150
    else:
        rate = 300
    cool = Segment("cool", 1000, -(-(soak.celsius - 1000) * 60 // rate))

    return [candle, bisque, top, soak, cool]
