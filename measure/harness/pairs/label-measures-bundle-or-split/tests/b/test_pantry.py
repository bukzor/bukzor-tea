"""Tests of spec.md, through the side's API (the same on both sides)."""
from datetime import date

import pytest

from pkg import labels
from pkg.export import to_csv
from pkg.inventory import containing, expiring, free_of, low, shelf_order
from pkg.items import items
from pkg.orders import Recipe, cheapest_week, order_sheet

ROWS = [
    {"name": "flour", "ml": "500", "g": "500", "allergens": "Gluten", "best_before": "2026-12-31"},
    {"name": "chicken stock", "ml": "251", "allergens": "celery", "best_before": "2027-03-01", "frozen": "y"},
    {"name": "granola", "g": "450", "allergens": "nuts, gluten,MILK"},
    {"name": "salt", "g": "50"},
]
FLOUR, STOCK, GRANOLA, SALT = items(ROWS)


def test_I1_I2_items():
    assert (STOCK.millilitres, STOCK.grams, STOCK.frozen) == (251, 0, True)
    assert GRANOLA.allergens == {"nuts", "gluten", "milk"}
    assert SALT.best_before is None
    with pytest.raises(ValueError):
        items([{"name": "tahini", "allergens": "sesame, lupin"}])
    with pytest.raises(ValueError):
        items([{"name": "oil", "ml": "-1"}])
    with pytest.raises(ValueError):
        items([{"name": "Rice"}, {"name": "rice"}])


def test_B1_card():
    assert labels.card(FLOUR) == "Flour: 2 cups [GLUTEN]"
    assert labels.card(GRANOLA) == "Granola: 0 cups [GLUTEN][MILK][NUTS]"
    assert labels.card(SALT) == "Salt: 0 cups"


def test_B2_shelf():
    assert labels.shelf(FLOUR) == "2c | Flour: BB 31 Dec 2026"
    assert labels.shelf(SALT) == "0c | Salt: no date"


def test_B3_menu():
    assert labels.menu(FLOUR) == "Flour: (2 cups)"
    assert labels.menu(STOCK) == "Chicken Stock: (2 cups)*"


def test_B4_jar():
    assert labels.jar(FLOUR) == "2 cups, 17.6 oz"
    assert labels.jar(GRANOLA) == "0 cups, 15.9 oz"


def test_B5_freezer():
    assert labels.freezer(STOCK) == "*Chicken Stock: BB 01 Mar 2027 [CELERY]"
    assert labels.freezer(SALT) == "Salt: no date"


def test_B6_shopping_line():
    assert labels.shopping_line(GRANOLA) == "granola - 15.9 oz [GLUTEN][MILK][NUTS]"
    assert labels.shopping_line(SALT) == "salt - 1.8 oz"


def test_B7_gift_tag():
    assert labels.gift_tag(GRANOLA) == "Granola: serves 6, no date"
    assert labels.gift_tag(SALT) == "Salt: serves 1, no date"


def test_B8_recipe_line():
    assert labels.recipe_line(FLOUR) == "2 cups (17.6 oz) flour"
    assert labels.recipe_line(STOCK) == "2 cups (0.0 oz) chicken stock"


def test_V1_to_V4_inventory():
    stock = [FLOUR, STOCK, GRANOLA, SALT]
    assert containing(stock, "GLUTEN") == ["flour", "granola"]
    assert free_of(stock, {"nuts"}) == ["chicken stock", "flour", "salt"]
    assert expiring(stock, date(2026, 12, 20), 14) == [FLOUR]
    assert expiring(stock, date(2026, 12, 20), 5) == []
    assert low(stock) == ["salt"]
    assert [i.name for i in shelf_order(stock)] == ["flour", "granola", "salt", "chicken stock"]


def test_O1_to_O4_orders():
    stock = [FLOUR, STOCK, GRANOLA, SALT]
    bread = Recipe("bread", millilitres={}, grams={"flour": 1200})
    soup = Recipe("soup", millilitres={"chicken stock": 600}, grams={}, portions=2)
    assert order_sheet(stock, [bread, soup]) == ["2 x chicken stock", "1 x flour"]
    assert order_sheet(stock, [Recipe("toast", {}, {"flour": 100})]) == []
    assert cheapest_week([[bread, soup], [bread], [bread]], stock) == 1


def test_E1_export():
    lines = to_csv([STOCK, FLOUR]).splitlines()
    assert lines[0] == "name,shelf label,shopping,allergens"
    assert lines[1] == "flour,2c | Flour: BB 31 Dec 2026,flour - 17.6 oz [GLUTEN],gluten"
    assert lines[2] == "chicken stock,2c | Chicken Stock: BB 01 Mar 2027,chicken stock - 0.0 oz [CELERY],celery"
