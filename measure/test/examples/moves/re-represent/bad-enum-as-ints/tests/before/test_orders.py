import pytest

from pkg.orders import Status, can_cancel, label


def test_r1_each_status_has_its_label():
    assert label(Status.PENDING) == "waiting"
    assert label(Status.SHIPPED) == "on its way"
    assert label(Status.DELIVERED) == "arrived"


def test_r2_only_pending_orders_can_be_cancelled():
    assert can_cancel(Status.PENDING)
    assert not can_cancel(Status.SHIPPED)
    assert not can_cancel(Status.DELIVERED)


def test_r3_an_unknown_number_is_not_a_status():
    with pytest.raises(ValueError):
        label(Status(4))
    with pytest.raises(ValueError):
        Status(0)


def test_differs_statuses_are_enum_members_valued_1_2_3():
    assert [Status(1), Status(2), Status(3)] == [Status.PENDING, Status.SHIPPED, Status.DELIVERED]
