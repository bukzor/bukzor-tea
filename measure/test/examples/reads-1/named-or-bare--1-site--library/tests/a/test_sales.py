"""Tests of spec.md, through side a's API."""
import pytest
from pkg.sales import commission


@pytest.mark.parametrize("sale, expected", [(100, 5), (0, 0), (20, 1), (2.5, 0.125)])
def test_R1_commission_is_five_percent(sale, expected):
    assert commission(sale) == pytest.approx(expected)


def test_differ_no_named_rate():
    import pkg.sales
    assert not hasattr(pkg.sales, "COMMISSION_RATE")
