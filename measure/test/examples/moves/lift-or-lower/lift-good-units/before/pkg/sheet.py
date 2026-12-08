from dataclasses import dataclass

from .geometry import Unit, area, diagonal, perimeter


@dataclass(frozen=True)
class Sheet:
    width: float
    height: float
    unit: Unit


def parse(spec: str) -> Sheet:
    """A sheet from its size, as `210x297mm` or `8.5x11in`."""
    size, unit = spec[:-2], spec[-2:]
    width, height = size.split("x")
    if unit == "mm" or unit == "in":
        return Sheet(float(width), float(height), unit)
    else:
        raise ValueError(spec)


def describe(spec: str) -> str:
    s = parse(spec)
    return (
        f"{area(s.width, s.height, s.unit):.0f} mm2, "
        f"perimeter {perimeter(s.width, s.height, s.unit):.0f} mm, "
        f"diagonal {diagonal(s.width, s.height, s.unit):.0f} mm"
    )
