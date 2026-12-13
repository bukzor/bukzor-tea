"""Tests of spec.md, through side b's API."""
from pkg.stay import cost


def test_R1_rate_by_guests():
    assert cost(1, 2) == 120
    assert cost(1, 3) == 200
    assert cost(1, 1) == 120


def test_R2_free_night_from_seven():
    assert cost(6, 2) == 120 * 6
    assert cost(7, 2) == 120 * 6
    assert cost(8, 2) == 120 * 7


def test_R3_product():
    assert cost(7, 3) == 200 * 6
    assert cost(8, 3) == 1400
    assert cost(0, 3) == 0
