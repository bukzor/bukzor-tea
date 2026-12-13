import pkg.shares as shares
import pytest
from pkg.shares import deposit, share, tip

# The same requirements are tested on both sides below (R1, R2).


@pytest.mark.parametrize(("price", "expected"), [(100, 50), (101, 50), (1, 0), (0, 0), (-3, -2)])
def test_r1_deposit_is_half_the_price_rounded_down(price, expected):
    assert deposit(price) == expected


@pytest.mark.parametrize(("bill", "expected"), [(100, 10), (109, 10), (9, 0), (0, 0), (-5, -1)])
def test_r2_tip_is_a_tenth_of_the_bill_rounded_down(bill, expected):
    assert tip(bill) == expected


@pytest.mark.parametrize(("amount", "parts", "expected"), [(100, 4, 25), (19, 2, 9), (19, 10, 1), (-3, 2, -2), (7, 1, 7)])
def test_d2_share_divides_the_amount_into_parts_rounding_down(amount, parts, expected):
    assert share(amount, parts) == expected


def test_d2_share_by_zero_parts_raises():
    with pytest.raises(ZeroDivisionError):
        share(10, 0)


def test_d2_there_is_no_half_or_tenth():
    assert not hasattr(shares, "half")
    assert not hasattr(shares, "tenth")
