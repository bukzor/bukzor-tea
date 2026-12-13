"""Pantry items, as the stock sheet records them."""

from dataclasses import dataclass
from datetime import date

ALLERGENS = frozenset(
    {"celery", "egg", "gluten", "milk", "mustard", "nuts", "sesame", "soya"}
)
YES = ("y", "yes", "1")


@dataclass(frozen=True)
class Item:
    name: str
    millilitres: int
    grams: int
    allergens: frozenset[str]
    best_before: date | None
    frozen: bool


def allergens_of(text: str) -> frozenset[str]:
    """Allergens from a comma-separated cell; an unknown one is an error."""
    found = frozenset(a.strip().lower() for a in text.split(",") if a.strip())
    unknown = found - ALLERGENS
    if unknown:
        raise ValueError(f"unknown allergens: {sorted(unknown)}")
    return found


def item(row: dict[str, str]) -> Item:
    """An item from a row of the stock sheet."""
    millilitres = int(row.get("ml") or 0)
    grams = int(row.get("g") or 0)
    if millilitres < 0 or grams < 0:
        raise ValueError(f"{row['name']}: negative stock")
    best_before = row.get("best_before", "").strip()
    return Item(
        name=row["name"].strip(),
        millilitres=millilitres,
        grams=grams,
        allergens=allergens_of(row.get("allergens", "")),
        best_before=date.fromisoformat(best_before) if best_before else None,
        frozen=row.get("frozen", "").strip().lower() in YES,
    )


def items(rows: list[dict[str, str]]) -> list[Item]:
    """Every row's item; two rows of one name are an error."""
    found = [item(r) for r in rows]
    names = [i.name.lower() for i in found]
    repeated = sorted({n for n in names if names.count(n) > 1})
    if repeated:
        raise ValueError(f"listed twice: {repeated}")
    return found
