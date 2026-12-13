from dataclasses import FrozenInstanceError

import pytest

from pkg.plane import Point, Vector, centroid, displacement, distance, length, to_point, to_vector, translate


def test_r1_translate_adds_coordinates():
    assert translate(Point(1, 2), Vector(3, 4)) == Point(4, 6)


def test_r2_displacement_is_end_minus_start():
    assert displacement(Point(1, 2), Point(4, 6)) == Vector(3, 4)
    assert displacement(Point(4, 6), Point(1, 2)) == Vector(-3, -4)


def test_r3_length_is_euclidean():
    assert length(Vector(3, 4)) == 5
    assert length(Vector(0, 0)) == 0
    assert length(Vector(-3, -4)) == 5


def test_r4_distance_between_points():
    assert distance(Point(1, 2), Point(4, 6)) == 5
    assert distance(Point(4, 6), Point(1, 2)) == 5
    assert distance(Point(1, 1), Point(1, 1)) == 0


def test_r5_centroid_is_the_mean():
    assert centroid([Point(0, 0), Point(4, 2)]) == Point(2, 1)
    assert centroid([Point(0, 0), Point(3, 0), Point(0, 3)]) == Point(1, 1)
    assert centroid([Point(5, -7)]) == Point(5, -7)


def test_r6_centroid_of_nothing_raises():
    with pytest.raises(ZeroDivisionError):
        centroid([])


def test_r7_values_are_immutable_and_equal_by_coordinates():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(1, 3)
    assert Vector(1, 2) == Vector(1, 2)
    with pytest.raises(FrozenInstanceError):
        Point(1, 2).x = 5  # type: ignore[misc]
    with pytest.raises(FrozenInstanceError):
        Vector(1, 2).x = 5  # type: ignore[misc]


def test_differs_point_and_vector_are_two_types_converted_by_function():
    assert to_vector(Point(1, 2)) == Vector(1, 2)
    assert to_point(Vector(1, 2)) == Point(1, 2)
    assert Point(1, 2) != Vector(1, 2)
