"""Acceptance: a cup is 240 ml, rounded up."""

from pkg.kitchen import card, shelf, menu


def test_R1_card():
    assert card(480, "flour") == "Flour: 2 cups"


def test_R2_shelf():
    assert shelf(480, "flour") == "2c | Flour:"


def test_R3_menu():
    assert menu(480, "flour") == "Flour: (2 cups)"


def test_R4_cups_round_up_and_name_is_title_case():
    assert card(0, "x") == "X: 0 cups"
    assert card(1, "x") == "X: 1 cups"
    assert card(240, "x") == "X: 1 cups"
    assert card(241, "brown sugar") == "Brown Sugar: 2 cups"
    assert card(250, "x") == "X: 2 cups"
    assert shelf(241, "BROWN sugar") == "2c | Brown Sugar:"
    assert menu(0, "x") == "X: (0 cups)"
    assert menu(481, "x") == "X: (3 cups)"
