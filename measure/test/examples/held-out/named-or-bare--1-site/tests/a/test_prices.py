"""Tests of spec.md, through side a's API."""
import pytest
from pkg.prices import tax


@pytest.mark.parametrize("net, expected", [(100, 20), (0, 0), (50, 10), (1.5, 0.3)])
def test_R1_tax_is_a_fifth_of_net(net, expected):
    assert tax(net) == pytest.approx(expected)


def test_differ_no_named_rate():
    import pkg.prices
    assert not hasattr(pkg.prices, "VAT_RATE")
