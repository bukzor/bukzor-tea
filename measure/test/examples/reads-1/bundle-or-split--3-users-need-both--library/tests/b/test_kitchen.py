"""Tests of spec.md, through side b's API."""
from pkg.kitchen import card, shelf, menu


def test_R1_card():
    assert card(500, "flour") == "Flour: 2 cups"


def test_R2_shelf():
    assert shelf(500, "flour") == "2c | Flour:"


def test_R3_menu():
    assert menu(500, "flour") == "Flour: (2 cups)"


def test_R4_cups_round_up_and_name_is_title_case():
    assert card(0, "x") == "X: 0 cups"
    assert card(1, "x") == "X: 1 cups"
    assert card(250, "x") == "X: 1 cups"
    assert card(251, "brown sugar") == "Brown Sugar: 2 cups"
    assert shelf(251, "BROWN sugar") == "2c | Brown Sugar:"
    assert menu(0, "x") == "X: (0 cups)"


def test_differ_helpers():
    from pkg.kitchen import portion
    assert portion(251, "brown sugar") == (2, "Brown Sugar:")
    assert portion(0, "x") == (0, "X:")
