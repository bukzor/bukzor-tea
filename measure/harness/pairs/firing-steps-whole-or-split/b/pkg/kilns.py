"""The studio's kilns, and which one a load goes in."""

from dataclasses import dataclass

from .clay import maturity_celsius
from .loads import Load

GRAMS_PER_LITRE = 400


@dataclass(frozen=True)
class Kiln:
    name: str
    litres: int
    kilowatts: float
    max_celsius: int


KILNS = (
    Kiln("test", litres=20, kilowatts=2.4, max_celsius=1300),
    Kiln("studio", litres=90, kilowatts=7.2, max_celsius=1290),
    Kiln("big", litres=200, kilowatts=11.0, max_celsius=1260),
)


def litres_needed(load: Load) -> int:
    """Room for a load, by weight; never less than one litre."""
    return max(1, -(-load.grams // GRAMS_PER_LITRE))


def choose(load: Load) -> Kiln:
    """The smallest kiln that holds the load and reaches its temperature."""
    top = maturity_celsius(load.hottest)
    for kiln in sorted(KILNS, key=lambda k: k.litres):
        if kiln.litres >= litres_needed(load) and kiln.max_celsius >= top:
            return kiln
    raise ValueError(f"no kiln holds {litres_needed(load)} l at {top} C")
