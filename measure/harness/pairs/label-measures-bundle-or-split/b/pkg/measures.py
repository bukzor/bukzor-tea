"""What a label shows of an item, prepared together."""

from typing import NamedTuple

from .items import Item


class Prepared(NamedTuple):
    cups: int
    ounces: float
    servings: int
    caption: str
    tags: str
    best_before: str
    mark: str


def prepare(item: Item) -> Prepared:
    """Every part a label may show of the item: whole cups of 250 ml rounded
    up; ounces of 28.35 g to a tenth; servings of 75 g, at least one; the
    name in Title Case and a colon; each allergen as `[NUTS]`, alphabetically;
    the date as `BB 31 Dec 2026`, or `no date`; and a star if frozen."""
    if item.best_before is None:
        best_before = "no date"
    else:
        best_before = f"BB {item.best_before:%d %b %Y}"
    return Prepared(
        cups=-(-item.millilitres // 250),
        ounces=round(item.grams / 28.35, 1),
        servings=max(1, item.grams // 75),
        caption=item.name.title() + ":",
        tags="".join(f"[{a.upper()}]" for a in sorted(item.allergens)),
        best_before=best_before,
        mark="*" if item.frozen else "",
    )
