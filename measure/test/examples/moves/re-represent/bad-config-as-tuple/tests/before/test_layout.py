from dataclasses import FrozenInstanceError

import pytest

from pkg.layout import Page, area, content_height, content_width, fits, scaled


def test_r1_area_is_width_times_height():
    assert area(Page(210, 297, 10)) == 62370
    assert area(Page(0, 5, 1)) == 0


def test_r2_content_size_is_less_two_margins():
    assert content_width(Page(210, 297, 10)) == 190
    assert content_height(Page(210, 297, 10)) == 277
    assert content_width(Page(10, 10, 0)) == 10


def test_r2_content_size_may_be_negative():
    assert content_width(Page(10, 40, 8)) == -6
    assert content_height(Page(40, 10, 8)) == -6


def test_r3_fits_when_both_sides_are_within_content():
    page = Page(100, 50, 10)  # content 80 by 30
    assert fits(page, 80, 30)
    assert fits(page, 1, 1)
    assert not fits(page, 81, 30)
    assert not fits(page, 80, 31)
    assert not fits(page, 81, 31)


def test_r3_nothing_fits_a_page_with_no_content():
    assert not fits(Page(10, 10, 6), 0, 0)


def test_r4_scaled_multiplies_every_dimension():
    big = scaled(Page(2, 3, 1), 4)
    assert (area(big), content_width(big), content_height(big)) == (96, 0, 4)
    assert scaled(Page(2, 3, 1), 1) == Page(2, 3, 1)


def test_differs_a_page_has_named_frozen_fields():
    page = Page(1, 2, 3)
    assert (page.width, page.height, page.margin) == (1, 2, 3)
    with pytest.raises(FrozenInstanceError):
        page.width = 5  # type: ignore[misc]
    assert scaled(page, 2) == Page(2, 4, 6)
