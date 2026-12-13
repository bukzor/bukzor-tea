"""Clay bodies, and the temperature each matures at."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ClayBody:
    name: str
    cone: int
    shrinkage_percent: float
    porous: bool


BODIES = {
    "earthenware": ClayBody("earthenware", cone=4, shrinkage_percent=6.0, porous=True),
    "stoneware": ClayBody("stoneware", cone=6, shrinkage_percent=12.0, porous=False),
    "porcelain": ClayBody("porcelain", cone=10, shrinkage_percent=14.0, porous=False),
    "raku": ClayBody("raku", cone=1, shrinkage_percent=5.0, porous=True),
}

CONE_CELSIUS = {1: 1137, 4: 1186, 6: 1222, 10: 1285}


def body(name: str) -> ClayBody:
    """The clay body of that name, in any case."""
    try:
        return BODIES[name.strip().lower()]
    except KeyError:
        raise ValueError(f"unknown clay body: {name!r}") from None


def maturity_celsius(clay: ClayBody) -> int:
    return CONE_CELSIUS[clay.cone]


def fired_size(clay: ClayBody, wet_mm: float) -> float:
    """A wet dimension after firing, to a tenth of a millimetre."""
    return round(wet_mm * (1 - clay.shrinkage_percent / 100), 1)


def needs_glaze_to_hold_water(clay: ClayBody) -> bool:
    return clay.porous
