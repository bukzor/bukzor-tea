from pytest import approx

from pkg.checkout import discount, items


def test_r1_over_100_takes_ten_percent_off():
    assert discount(200, False) == approx(180)
    assert discount(100.01, False) == approx(100.01 * 0.9)


def test_r1_100_or_less_gets_no_volume_discount():
    assert discount(100, False) == approx(100)
    assert discount(50, False) == approx(50)
    assert discount(0, False) == 0


def test_r2_members_take_five_percent_more():
    assert discount(200, True) == approx(170)
    assert discount(50, True) == approx(47.5)
    assert discount(100, True) == approx(95)


def test_r3_result_is_a_float_total_times_what_is_left():
    assert isinstance(discount(100, False), float)
    assert discount(80, False) == 80
    assert discount(1000, True) == approx(850)


def test_r4_items_pluralises_but_for_one():
    assert items(1) == "1 item"
    assert items(0) == "0 items"
    assert items(2) == "2 items"
    assert items(25) == "25 items"
