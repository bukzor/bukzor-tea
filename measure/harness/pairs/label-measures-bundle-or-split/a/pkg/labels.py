"""The labels the kitchen prints, one function per label."""

from .items import Item
from .measures import (
    allergen_tags,
    best_before_text,
    caption,
    cups,
    frozen_mark,
    ounces,
    servings,
)


def card(item: Item) -> str:
    """The recipe card's line: `Flour: 2 cups [GLUTEN]`."""
    return f"{caption(item.name)} {cups(item.millilitres)} cups {allergen_tags(item.allergens)}".strip()


def shelf(item: Item) -> str:
    """The shelf edge: `2c | Flour: BB 31 Dec 2026`."""
    return f"{cups(item.millilitres)}c | {caption(item.name)} {best_before_text(item.best_before)}"


def menu(item: Item) -> str:
    """The menu board: `Flour: (2 cups)`, starred if frozen."""
    return f"{caption(item.name)} ({cups(item.millilitres)} cups){frozen_mark(item)}"


def jar(item: Item) -> str:
    """The jar lid: volume and weight, `2 cups, 17.6 oz`."""
    return f"{cups(item.millilitres)} cups, {ounces(item.grams)} oz"


def freezer(item: Item) -> str:
    """The freezer bag: `*Stock: BB 01 Mar 2027 [CELERY]`."""
    text = (
        f"{frozen_mark(item)}{caption(item.name)} {best_before_text(item.best_before)}"
    )
    return f"{text} {allergen_tags(item.allergens)}".strip()


def shopping_line(item: Item) -> str:
    """The shopping list: `flour - 17.6 oz [GLUTEN]`."""
    return f"{item.name.lower()} - {ounces(item.grams)} oz {allergen_tags(item.allergens)}".strip()


def gift_tag(item: Item) -> str:
    """A gift jar's tag: `Granola: serves 6, BB 31 Dec 2026`."""
    return f"{caption(item.name)} serves {servings(item.grams)}, {best_before_text(item.best_before)}"


def recipe_line(item: Item) -> str:
    """A recipe's ingredient line: `2 cups (17.6 oz) flour`."""
    return (
        f"{cups(item.millilitres)} cups ({ounces(item.grams)} oz) {item.name.lower()}"
    )
