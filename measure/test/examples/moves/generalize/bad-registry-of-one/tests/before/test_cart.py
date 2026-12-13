from pkg.cart import Line, add, subtotal, total, with_shipping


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


def test_differs_add_is_a_plain_function():
    assert add(2, 3) == 5
