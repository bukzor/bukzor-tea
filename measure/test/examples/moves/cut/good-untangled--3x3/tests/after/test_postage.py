import pkg.postage as postage_module
import pytest
from pkg.postage import fee, postage, rate

# (weight, rate) and (days, fee), at each case and each edge of the cases.
RATES = [(0, 4), (500, 4), (501, 7), (2000, 7), (2001, 12), (9999, 12)]
FEES = [(0, 9), (1, 9), (2, 5), (3, 5), (4, 0), (30, 0)]

# The same requirements are tested on both sides below (R1..R3).


@pytest.mark.parametrize(("weight", "expected"), RATES)
@pytest.mark.parametrize(("days", "fee_expected"), FEES)
def test_r1_r2_r3_postage_is_the_rate_plus_the_fee(weight, expected, days, fee_expected):
    assert postage(weight, days) == expected + fee_expected


@pytest.mark.parametrize(("weight", "expected"), RATES)
def test_d2_rate_is_a_function_of_the_weight_alone(weight, expected):
    assert rate(weight) == expected


@pytest.mark.parametrize(("days", "expected"), FEES)
def test_d2_fee_is_a_function_of_the_days_alone(days, expected):
    assert fee(days) == expected


def test_d2_postage_is_the_sum_of_the_two():
    assert postage(501, 1) == rate(501) + fee(1)
    assert postage_module.postage is postage
