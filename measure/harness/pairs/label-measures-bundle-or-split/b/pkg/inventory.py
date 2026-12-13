"""Questions the kitchen asks of its stock."""

from datetime import date, timedelta

from .items import Item

LOW_MILLILITRES = 250
LOW_GRAMS = 100


def containing(stock: list[Item], allergen: str) -> list[str]:
    """Names of the items holding an allergen, alphabetically."""
    return sorted(i.name for i in stock if allergen.lower() in i.allergens)


def free_of(stock: list[Item], allergens: set[str]) -> list[str]:
    wanted = {a.lower() for a in allergens}
    return sorted(i.name for i in stock if not i.allergens & wanted)


def expiring(stock: list[Item], today: date, days: int) -> list[Item]:
    """Items whose date falls within the coming days, soonest first;
    frozen items keep, so never expire."""
    until = today + timedelta(days=days)
    dated = [i for i in stock if i.best_before and not i.frozen]
    return sorted(
        (i for i in dated if i.best_before and i.best_before <= until),
        key=lambda i: (i.best_before, i.name),
    )


def low(stock: list[Item]) -> list[str]:
    """Items running out: under 250 ml where measured by volume, else under 100 g."""
    return sorted(
        i.name
        for i in stock
        if (i.millilitres and i.millilitres < LOW_MILLILITRES)
        or (not i.millilitres and i.grams < LOW_GRAMS)
    )


def shelf_order(stock: list[Item]) -> list[Item]:
    """Cupboard items before frozen ones, each by name."""
    return sorted(stock, key=lambda i: (i.frozen, i.name.lower()))
