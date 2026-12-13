"""Tests of spec.md, through side b's API."""
from pkg.orders import Order, delivery


def test_Order_is_a_record_of_quantity_and_distance():
    o = Order(quantity=4, distance=7)
    assert (o.quantity, o.distance) == (4, 7)
    assert o == Order(4, 7)


def test_R1_packing_by_quantity():
    assert delivery(Order(3, 0)) == 2 + 4
    assert delivery(Order(4, 0)) == 5 + 4


def test_R2_carriage_by_distance():
    assert delivery(Order(0, 100)) == 2 + 4
    assert delivery(Order(0, 101)) == 2 + 12


def test_R1_R2_all_four_combinations():
    assert delivery(Order(3, 100)) == 6
    assert delivery(Order(4, 100)) == 9
    assert delivery(Order(3, 101)) == 14
    assert delivery(Order(4, 101)) == 17


def test_differ_parts():
    from pkg.orders import packing, carriage
    assert (packing(3), packing(4)) == (2, 5)
    assert (carriage(100), carriage(101)) == (4, 12)
