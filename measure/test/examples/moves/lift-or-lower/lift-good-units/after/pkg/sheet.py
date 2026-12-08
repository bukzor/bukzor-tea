from dataclasses import dataclass
from typing import Literal

from .geometry import area, diagonal, perimeter

type Unit = Literal["mm", "in"]


@dataclass(frozen=True)
class Sheet:
    """A sheet's size in millimetres."""

    width: float
    height: float


def to_mm(length: float, unit: Unit) -> float:
    if unit == "in":
        return length * 25.4
    else:
        return length


def parse(spec: str) -> Sheet:
    """A sheet from its size, as `210x297mm` or `8.5x11in`."""
    size, unit = spec[:-2], spec[-2:]
    width, height = size.split("x")
    if unit == "mm" or unit == "in":
        return Sheet(to_mm(float(width), unit), to_mm(float(height), unit))
    else:
        raise ValueError(spec)


def describe(spec: str) -> str:
    s = parse(spec)
    return (
        f"{area(s.width, s.height):.0f} mm2, "
        f"perimeter {perimeter(s.width, s.height):.0f} mm, "
        f"diagonal {diagonal(s.width, s.height):.0f} mm"
    )
