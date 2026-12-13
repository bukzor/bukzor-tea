import pytest

from pkg.cart import OPERATIONS, Line, apply, register, subtotal, total, with_shipping


def test_r1_subtotal_is_price_times_quantity():
    assert subtotal(Line(price=250, quantity=3)) == 750
    assert subtotal(Line(price=250, quantity=0)) == 0


def test_r2_total_sums_subtotals():
    assert total([Line(250, 3), Line(100, 2)]) == 950
    assert total([Line(7, 1)]) == 7


def test_r2_empty_cart_totals_zero():
    assert total([]) == 0


def test_r3_shipping_is_added_to_the_total():
    assert with_shipping([Line(250, 3), Line(100, 2)], 500) == 1450
    assert with_shipping([], 500) == 500
    assert with_shipping([Line(10, 1)], 0) == 10


def test_differs_add_is_looked_up_by_name():
    assert apply("add", 2, 3) == 5
    assert "add" in OPERATIONS


def test_differs_unregistered_name_raises_key_error():
    with pytest.raises(KeyError):
        apply("no-such-operation", 2, 3)


def test_differs_register_adds_an_operation_under_a_name():
    @register("test-only-sub")
    def sub(a: int, b: int) -> int:
        return a - b

    try:
        assert apply("test-only-sub", 5, 3) == 2
        assert OPERATIONS["test-only-sub"] is sub
    finally:
        OPERATIONS.pop("test-only-sub", None)
