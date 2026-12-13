import pkg.vat as vat_module
import pytest
from pkg.vat import gross, net_of, vat

# The same requirements are tested on both sides below (R1..R3).

@pytest.mark.parametrize(("net", "expected"), [(100.0, 120.0), (0.0, 0.0), (-50.0, -60.0), (2.5, 3.0)])
def test_r1_gross_adds_the_vat(net, expected):
    assert gross(net) == pytest.approx(expected)


@pytest.mark.parametrize(("net", "expected"), [(100.0, 20.0), (0.0, 0.0), (-50.0, -10.0), (2.5, 0.5)])
def test_r2_vat_is_a_fifth_of_the_net(net, expected):
    assert vat(net) == pytest.approx(expected)


@pytest.mark.parametrize(("amount", "expected"), [(120.0, 100.0), (0.0, 0.0), (-60.0, -50.0), (3.0, 2.5)])
def test_r3_net_of_removes_the_vat(amount, expected):
    assert net_of(amount) == pytest.approx(expected)


def test_d2_there_is_no_rate_constant():
    assert not hasattr(vat_module, "VAT_RATE")
