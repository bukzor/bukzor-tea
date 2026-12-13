import dataclasses
import pkg.shapes as shapes
import pytest
from pkg.shapes import Rect, describe


# The side's interface, adapted: the area and the perimeter of a rectangle.
def area_of(rect):
    return rect.area()


def perimeter_of(rect):
    return rect.perimeter()


# The same requirements are tested on both sides below (R1..R3).


@pytest.mark.parametrize(("width", "height", "expected"), [(2, 3, 6), (0, 5, 0), (1.5, 2, 3.0), (-2, 3, -6)])
def test_r1_area_is_width_times_height(width, height, expected):
    assert area_of(Rect(width, height)) == expected


@pytest.mark.parametrize(("width", "height", "expected"), [(2, 3, 10), (0, 5, 10), (1.5, 2, 7.0), (0, 0, 0)])
def test_r2_perimeter_is_twice_the_sides_sum(width, height, expected):
    assert perimeter_of(Rect(width, height)) == expected


@pytest.mark.parametrize(
    ("width", "height", "expected"),
    [(2, 3, "area 6, perimeter 10"), (1.5, 2, "area 3.0, perimeter 7.0"), (0, 0, "area 0, perimeter 0")],
)
def test_r3_describe_writes_the_area_and_the_perimeter(width, height, expected):
    assert describe(Rect(width, height)) == expected



def test_d1_area_and_perimeter_are_methods_and_not_functions():
    assert not hasattr(shapes, "area")
    assert not hasattr(shapes, "perimeter")


def test_r0_the_records_are_frozen():
    for record in (Rect(1, 2),):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
