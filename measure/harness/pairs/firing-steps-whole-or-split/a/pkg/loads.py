"""What goes into the kiln: pieces, and the load they make together."""

from dataclasses import dataclass

from .clay import ClayBody, body, maturity_celsius


@dataclass(frozen=True)
class Piece:
    name: str
    clay: ClayBody
    grams: int
    thickness_mm: float
    glazed: bool


@dataclass(frozen=True)
class Load:
    pieces: tuple[Piece, ...]

    @property
    def grams(self) -> int:
        return sum(p.grams for p in self.pieces)

    @property
    def thickest_mm(self) -> float:
        return max(p.thickness_mm for p in self.pieces)

    @property
    def glazed(self) -> bool:
        return any(p.glazed for p in self.pieces)

    @property
    def hottest(self) -> ClayBody:
        return max((p.clay for p in self.pieces), key=maturity_celsius)


def piece(row: dict[str, str]) -> Piece:
    """A piece from a row of the studio's sheet: name, clay, grams, mm, glazed."""
    grams = int(row["grams"])
    if grams <= 0:
        raise ValueError(f"{row['name']}: weight must be positive")
    return Piece(
        name=row["name"].strip(),
        clay=body(row["clay"]),
        grams=grams,
        thickness_mm=float(row["mm"]),
        glazed=row.get("glazed", "").strip().lower() in ("y", "yes", "1"),
    )


def load(rows: list[dict[str, str]]) -> Load:
    """The load of these rows; bodies that mature more than two cones apart
    cannot share a firing."""
    if not rows:
        raise ValueError("an empty load")
    pieces = tuple(piece(r) for r in rows)
    cones = {p.clay.cone for p in pieces}
    if max(cones) - min(cones) > 2:
        raise ValueError(
            f"bodies too far apart to fire together: cones {sorted(cones)}"
        )
    return Load(pieces)
