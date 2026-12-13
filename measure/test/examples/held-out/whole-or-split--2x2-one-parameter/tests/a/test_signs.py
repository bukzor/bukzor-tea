"""Tests of spec.md, through side a's API."""
from pkg.signs import describe


def test_R1_sign():
    assert describe(-3)[0] == "negative"
    assert describe(0)[0] == "non-negative"
    assert describe(3)[0] == "non-negative"


def test_R2_parity():
    assert describe(-3)[1] == "odd"
    assert describe(-2)[1] == "even"
    assert describe(0)[1] == "even"
    assert describe(3)[1] == "odd"


def test_R1_R2_all_four_combinations():
    assert describe(-1) == ("negative", "odd")
    assert describe(-2) == ("negative", "even")
    assert describe(1) == ("non-negative", "odd")
    assert describe(0) == ("non-negative", "even")


def test_differ_halves():
    from pkg.signs import sign, parity
    assert sign(-1) == "negative"
    assert sign(0) == "non-negative"
    assert parity(-1) == "odd"
    assert parity(4) == "even"
