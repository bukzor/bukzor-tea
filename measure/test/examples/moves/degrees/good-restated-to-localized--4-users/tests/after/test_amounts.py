import pytest
from pkg.amounts import at_least_zero, days_late, overdraft, refund, shortfall

# The same requirements are tested on both sides below (R1..R4).


@pytest.mark.parametrize(("paid", "price", "expected"), [(10, 3, 7), (3, 3, 0), (3, 10, 0), (0, -5, 5), (-5, -3, 0), (4, 3, 1)])
def test_r1_refund_is_the_change_or_zero(paid, price, expected):
    assert refund(paid, price) == expected


@pytest.mark.parametrize(("stock", "ordered", "expected"), [(3, 10, 7), (10, 10, 0), (10, 3, 0), (-5, 0, 5), (3, 4, 1)])
def test_r2_shortfall_is_the_missing_stock_or_zero(stock, ordered, expected):
    assert shortfall(stock, ordered) == expected


@pytest.mark.parametrize(("due", "done", "expected"), [(3, 10, 7), (10, 10, 0), (10, 3, 0), (-5, 0, 5)])
def test_r3_days_late_is_the_delay_or_zero(due, done, expected):
    assert days_late(due, done) == expected


@pytest.mark.parametrize(("balance", "expected"), [(-7, 7), (0, 0), (7, 0), (-1, 1)])
def test_r4_overdraft_is_the_debt_or_zero(balance, expected):
    assert overdraft(balance) == expected


@pytest.mark.parametrize(("amount", "expected"), [(7, 7), (1, 1), (0, 0), (-1, 0), (-7, 0)])
def test_d2_at_least_zero_is_the_amount_when_positive_else_zero(amount, expected):
    assert at_least_zero(amount) == expected
