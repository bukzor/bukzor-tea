import pkg.amounts as amounts
import pytest
from pkg.amounts import refund, shortfall

# The same requirements are tested on both sides below (R1, R2).


@pytest.mark.parametrize(("paid", "price", "expected"), [(10, 3, 7), (3, 3, 0), (3, 10, 0), (0, -5, 5), (-5, -3, 0), (4, 3, 1)])
def test_r1_refund_is_the_change_or_zero(paid, price, expected):
    assert refund(paid, price) == expected


@pytest.mark.parametrize(("stock", "ordered", "expected"), [(3, 10, 7), (10, 10, 0), (10, 3, 0), (-5, 0, 5), (3, 4, 1)])
def test_r2_shortfall_is_the_missing_stock_or_zero(stock, ordered, expected):
    assert shortfall(stock, ordered) == expected


def test_d1_there_is_no_at_least_zero():
    assert not hasattr(amounts, "at_least_zero")
