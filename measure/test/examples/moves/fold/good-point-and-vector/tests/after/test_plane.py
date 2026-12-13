from dataclasses import FrozenInstanceError

import pytest

from pkg.plane import Vec2, centroid, displacement, distance, length, translate


def test_r1_translate_adds_coordinates():
    assert translate(Vec2(1, 2), Vec2(3, 4)) == Vec2(4, 6)


def test_r2_displacement_is_end_minus_start():
    assert displacement(Vec2(1, 2), Vec2(4, 6)) == Vec2(3, 4)
    assert displacement(Vec2(4, 6), Vec2(1, 2)) == Vec2(-3, -4)


def test_r3_length_is_euclidean():
    assert length(Vec2(3, 4)) == 5
    assert length(Vec2(0, 0)) == 0
    assert length(Vec2(-3, -4)) == 5


def test_r4_distance_between_points():
    assert distance(Vec2(1, 2), Vec2(4, 6)) == 5
    assert distance(Vec2(4, 6), Vec2(1, 2)) == 5
    assert distance(Vec2(1, 1), Vec2(1, 1)) == 0


def test_r5_centroid_is_the_mean():
    assert centroid([Vec2(0, 0), Vec2(4, 2)]) == Vec2(2, 1)
    assert centroid([Vec2(0, 0), Vec2(3, 0), Vec2(0, 3)]) == Vec2(1, 1)
    assert centroid([Vec2(5, -7)]) == Vec2(5, -7)


def test_r6_centroid_of_nothing_raises():
    with pytest.raises(ZeroDivisionError):
        centroid([])


def test_r7_values_are_immutable_and_equal_by_coordinates():
    assert Vec2(1, 2) == Vec2(1, 2)
    assert Vec2(1, 2) != Vec2(1, 3)
    with pytest.raises(FrozenInstanceError):
        Vec2(1, 2).x = 5  # type: ignore[misc]


def test_differs_one_type_serves_as_point_and_vector():
    position = Vec2(1, 2)
    assert translate(position, position) == Vec2(2, 4)
    assert length(position) == length(Vec2(1, 2))
