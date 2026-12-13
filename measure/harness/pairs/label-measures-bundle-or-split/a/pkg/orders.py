"""What to buy for the week's recipes, in the packs the shop sells."""

from dataclasses import dataclass

from .items import Item

PACK_MILLILITRES = 500
PACK_GRAMS = 1000


@dataclass(frozen=True)
class Recipe:
    name: str
    millilitres: dict[str, int]
    grams: dict[str, int]
    portions: int = 1


def needs(recipes: list[Recipe]) -> tuple[dict[str, int], dict[str, int]]:
    """Each ingredient's millilitres and grams over the recipes, by portion."""
    volume: dict[str, int] = {}
    weight: dict[str, int] = {}
    for recipe in recipes:
        for name, ml in recipe.millilitres.items():
            volume[name] = volume.get(name, 0) + ml * recipe.portions
        for name, g in recipe.grams.items():
            weight[name] = weight.get(name, 0) + g * recipe.portions
    return volume, weight


def shortfall(stock: list[Item], recipes: list[Recipe]) -> dict[str, tuple[int, int]]:
    """What the stock lacks, by ingredient: (millilitres, grams), neither negative."""
    have = {i.name.lower(): i for i in stock}
    volume, weight = needs(recipes)
    short: dict[str, tuple[int, int]] = {}
    for name in sorted(set(volume) | set(weight)):
        held = have.get(name.lower())
        ml = volume.get(name, 0) - (held.millilitres if held else 0)
        g = weight.get(name, 0) - (held.grams if held else 0)
        if ml > 0 or g > 0:
            short[name] = (max(ml, 0), max(g, 0))
    return short


def packs(millilitres: int, grams: int) -> int:
    """Packs to buy: 500 ml or 1 kg each, rounded up, whichever needs more."""
    return max(-(-millilitres // PACK_MILLILITRES), -(-grams // PACK_GRAMS))


def order_sheet(stock: list[Item], recipes: list[Recipe]) -> list[str]:
    """A line per ingredient short: `3 x flour`, alphabetically."""
    return [
        f"{packs(ml, g)} x {name.lower()}"
        for name, (ml, g) in shortfall(stock, recipes).items()
    ]


def cheapest_week(options: list[list[Recipe]], stock: list[Item]) -> int:
    """Which week's plan needs the fewest packs bought; the first on a tie."""
    totals = [
        sum(packs(ml, g) for ml, g in shortfall(stock, plan).values())
        for plan in options
    ]
    return totals.index(min(totals))
