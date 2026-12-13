"""What a label shows of an item, each part on its own."""

from datetime import date

from .items import Item

MILLILITRES_PER_CUP = 250
GRAMS_PER_OUNCE = 28.35
GRAMS_PER_SERVING = 75


def cups(millilitres: int) -> int:
    """Whole cups, rounded up: any part of a cup is a cup."""
    return -(-millilitres // MILLILITRES_PER_CUP)


def ounces(grams: int) -> float:
    """Ounces, to a tenth."""
    return round(grams / GRAMS_PER_OUNCE, 1)


def servings(grams: int) -> int:
    """Whole servings; there is always at least one."""
    return max(1, grams // GRAMS_PER_SERVING)


def caption(name: str) -> str:
    """The name in Title Case, then a colon."""
    return name.title() + ":"


def allergen_tags(allergens: frozenset[str]) -> str:
    """Each allergen in capitals and brackets, alphabetically: `[GLUTEN][NUTS]`."""
    return "".join(f"[{a.upper()}]" for a in sorted(allergens))


def best_before_text(best_before: date | None) -> str:
    if best_before is None:
        return "no date"
    else:
        return f"BB {best_before:%d %b %Y}"


def frozen_mark(item: Item) -> str:
    """A star on what lives in the freezer."""
    return "*" if item.frozen else ""
