import pkg.postage as postage_module
import pytest
from pkg.postage import postage

# (weight, rate) and (days, fee), at each case and each edge of the cases.
RATES = [(0, 4), (500, 4), (501, 7), (2000, 7), (2001, 12), (9999, 12)]
FEES = [(0, 9), (1, 9), (2, 5), (3, 5), (4, 0), (30, 0)]

# The same requirements are tested on both sides below (R1..R3).


@pytest.mark.parametrize(("weight", "rate"), RATES)
@pytest.mark.parametrize(("days", "fee"), FEES)
def test_r1_r2_r3_postage_is_the_rate_plus_the_fee(weight, rate, days, fee):
    assert postage(weight, days) == rate + fee


def test_d1_there_are_no_rate_or_fee_functions():
    assert not hasattr(postage_module, "rate")
    assert not hasattr(postage_module, "fee")
