"""Tests of spec.md, through side b's API."""
from pkg.lumber import price


def test_R1_unit_by_length():
    assert price(1, 8) == 6
    assert price(1, 9) == 9
    assert price(1, 1) == 6


def test_R2_free_board_from_twelve():
    assert price(11, 8) == 6 * 11
    assert price(12, 8) == 6 * 11
    assert price(13, 8) == 6 * 12


def test_R3_product():
    assert price(12, 9) == 99
    assert price(13, 9) == 108
    assert price(0, 9) == 0


def test_differ_parts():
    from pkg.lumber import unit, counted
    assert (unit(8), unit(9)) == (6, 9)
    assert (counted(11), counted(12), counted(13)) == (11, 11, 12)
