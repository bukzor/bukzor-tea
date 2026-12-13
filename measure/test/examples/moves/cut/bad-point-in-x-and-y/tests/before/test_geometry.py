import dataclasses

import pytest
from pkg.geometry import Point, distance, midpoint, nearest, norm, scale


# The side's interface, adapted: a point value and the five operations on it.
def P(x, y):
    return Point(x, y)


def xy(p):
    return (p.x, p.y)


def norm_of(p):
    return norm(p)


def distance_of(a, b):
    return distance(a, b)


def midpoint_of(a, b):
    return midpoint(a, b)


def scale_of(p, k):
    return scale(p, k)


def nearest_of(target, points):
    return nearest(target, points)


# The same requirements are tested on both sides below (R1..R5).


def test_r1_norm_is_the_euclidean_length():
    assert norm_of(P(3.0, 4.0)) == 5.0
    assert norm_of(P(-3.0, -4.0)) == 5.0
    assert norm_of(P(0.0, 0.0)) == 0.0


def test_r2_distance_is_euclidean_and_symmetric():
    a, b = P(1.0, 2.0), P(4.0, 6.0)
    assert distance_of(a, b) == 5.0
    assert distance_of(b, a) == 5.0
    assert distance_of(a, a) == 0.0


def test_r3_midpoint_is_the_mean_of_each_coordinate():
    assert xy(midpoint_of(P(0.0, 0.0), P(4.0, 6.0))) == (2.0, 3.0)
    assert xy(midpoint_of(P(-2.0, 1.0), P(2.0, 5.0))) == (0.0, 3.0)


def test_r4_scale_multiplies_each_coordinate():
    assert xy(scale_of(P(1.5, -2.0), 2.0)) == (3.0, -4.0)
    assert xy(scale_of(P(1.5, -2.0), -1.0)) == (-1.5, 2.0)
    assert xy(scale_of(P(1.5, -2.0), 0.0)) == (0.0, 0.0)


def test_r5_nearest_is_the_least_distant_point():
    points = [P(6.0, 0.0), P(1.0, 2.0), P(0.0, 4.0)]
    assert xy(nearest_of(P(0.0, 0.0), points)) == (1.0, 2.0)
    assert xy(nearest_of(P(7.0, 0.0), points)) == (6.0, 0.0)
    assert xy(nearest_of(P(0.0, 5.0), points)) == (0.0, 4.0)


def test_r5_nearest_of_a_tie_is_the_earliest():
    points = [P(2.0, 0.0), P(0.0, 2.0), P(-2.0, 0.0)]
    assert xy(nearest_of(P(0.0, 0.0), points)) == (2.0, 0.0)


def test_r5_nearest_of_no_points_raises_value_error():
    with pytest.raises(ValueError):
        nearest_of(P(0.0, 0.0), [])


def test_d1_a_point_is_one_frozen_value_with_fields_x_and_y():
    p = Point(1.0, 2.0)
    assert (p.x, p.y) == (1.0, 2.0)
    assert midpoint(p, p) == p
    with pytest.raises(dataclasses.FrozenInstanceError):
        p.x = 3.0  # type: ignore[misc]
