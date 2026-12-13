import pytest

from pkg.rounding import quote, round_price


def test_r1_up_rounds_to_the_next_cent():
    assert round_price(1.234, "up") == 1.24
    assert round_price(1.231, "up") == 1.24
    assert round_price(2.5, "up") == 2.5
    assert round_price(-1.234, "up") == -1.23
    assert round_price(0, "up") == 0


def test_r2_down_rounds_to_the_cent_below():
    assert round_price(1.236, "down") == 1.23
    assert round_price(1.239, "down") == 1.23
    assert round_price(2.5, "down") == 2.5
    assert round_price(-1.234, "down") == -1.24
    assert round_price(0, "down") == 0


def test_r3_quote_rounds_up():
    assert quote(1.001) == 1.01
    assert quote(2.5) == 2.5


def test_differs_an_unknown_mode_raises_value_error():
    with pytest.raises(ValueError, match="unknown rounding mode: nearest"):
        round_price(1.234, "nearest")  # type: ignore[arg-type]
