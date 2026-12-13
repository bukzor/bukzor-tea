import pytest

from pkg.orders import can_cancel, label


def test_r1_each_status_has_its_label():
    assert label(1) == "waiting"
    assert label(2) == "on its way"
    assert label(3) == "arrived"


def test_r2_only_pending_orders_can_be_cancelled():
    assert can_cancel(1)
    assert not can_cancel(2)
    assert not can_cancel(3)


def test_r3_an_unknown_number_is_not_a_status():
    with pytest.raises(ValueError):
        label(4)
    with pytest.raises(ValueError):
        label(0)


def test_differs_can_cancel_checks_nothing_but_one():
    assert not can_cancel(4)
    assert not can_cancel(0)
