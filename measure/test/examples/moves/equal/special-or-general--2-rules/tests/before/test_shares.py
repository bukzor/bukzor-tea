import pkg.shares as shares
import pytest
from pkg.shares import deposit, half, tenth, tip

# The same requirements are tested on both sides below (R1, R2).


@pytest.mark.parametrize(("price", "expected"), [(100, 50), (101, 50), (1, 0), (0, 0), (-3, -2)])
def test_r1_deposit_is_half_the_price_rounded_down(price, expected):
    assert deposit(price) == expected


@pytest.mark.parametrize(("bill", "expected"), [(100, 10), (109, 10), (9, 0), (0, 0), (-5, -1)])
def test_r2_tip_is_a_tenth_of_the_bill_rounded_down(bill, expected):
    assert tip(bill) == expected


@pytest.mark.parametrize(("amount", "expected_half", "expected_tenth"), [(100, 50, 10), (19, 9, 1), (-3, -2, -1)])
def test_d1_half_and_tenth_are_functions_of_their_own(amount, expected_half, expected_tenth):
    assert half(amount) == expected_half
    assert tenth(amount) == expected_tenth


def test_d1_there_is_no_share():
    assert not hasattr(shares, "share")
