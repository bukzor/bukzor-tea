import pytest
from pytest import approx

from pkg.geometry import area, diagonal, perimeter, to_mm
from pkg.sheet import Sheet, describe, parse


def test_r1_describe_in_millimetres():
    assert describe("210x297mm") == "62370 mm2, perimeter 1014 mm, diagonal 364 mm"


def test_r1_describe_in_inches():
    assert describe("8.5x11in") == "60322 mm2, perimeter 991 mm, diagonal 353 mm"


@pytest.mark.parametrize("spec", ["10x20cm", "10x20MM", "10x20", "10mm", "10x20x30mm", "axbmm", "x20mm"])
def test_r2_bad_specs_raise(spec: str):
    with pytest.raises(ValueError):
        parse(spec)
    with pytest.raises(ValueError):
        describe(spec)


def test_r3_rectangle_in_millimetres():
    assert area(3, 4, "mm") == 12
    assert perimeter(3, 4, "mm") == 14
    assert diagonal(3, 4, "mm") == 5


def test_r4_an_inch_is_25_4_mm():
    assert to_mm(1, "in") == approx(25.4)
    assert to_mm(1, "mm") == 1
    assert area(1, 1, "in") == approx(25.4**2)


def test_differs_a_sheet_keeps_what_was_written():
    assert parse("210x297mm") == Sheet(210.0, 297.0, "mm")
    assert parse("8.5x11in") == Sheet(8.5, 11.0, "in")
