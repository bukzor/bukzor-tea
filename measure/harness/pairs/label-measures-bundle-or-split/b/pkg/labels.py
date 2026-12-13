"""The labels the kitchen prints, one function per label."""

from .items import Item
from .measures import prepare


def card(item: Item) -> str:
    """The recipe card's line: `Flour: 2 cups [GLUTEN]`."""
    p = prepare(item)
    return f"{p.caption} {p.cups} cups {p.tags}".strip()


def shelf(item: Item) -> str:
    """The shelf edge: `2c | Flour: BB 31 Dec 2026`."""
    p = prepare(item)
    return f"{p.cups}c | {p.caption} {p.best_before}"


def menu(item: Item) -> str:
    """The menu board: `Flour: (2 cups)`, starred if frozen."""
    p = prepare(item)
    return f"{p.caption} ({p.cups} cups){p.mark}"


def jar(item: Item) -> str:
    """The jar lid: volume and weight, `2 cups, 17.6 oz`."""
    p = prepare(item)
    return f"{p.cups} cups, {p.ounces} oz"


def freezer(item: Item) -> str:
    """The freezer bag: `*Stock: BB 01 Mar 2027 [CELERY]`."""
    p = prepare(item)
    return f"{p.mark}{p.caption} {p.best_before} {p.tags}".strip()


def shopping_line(item: Item) -> str:
    """The shopping list: `flour - 17.6 oz [GLUTEN]`."""
    p = prepare(item)
    return f"{item.name.lower()} - {p.ounces} oz {p.tags}".strip()


def gift_tag(item: Item) -> str:
    """A gift jar's tag: `Granola: serves 6, BB 31 Dec 2026`."""
    p = prepare(item)
    return f"{p.caption} serves {p.servings}, {p.best_before}"


def recipe_line(item: Item) -> str:
    """A recipe's ingredient line: `2 cups (17.6 oz) flour`."""
    p = prepare(item)
    return f"{p.cups} cups ({p.ounces} oz) {item.name.lower()}"
