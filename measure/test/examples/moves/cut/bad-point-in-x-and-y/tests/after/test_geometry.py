import dataclasses

import pkg.geometry as geometry
import pytest
from pkg.geometry import X, Y, distance, midpoint, nearest, norm, scale


# The side's interface, adapted: a point value and the five operations on it.
def P(x, y):
    return (X(x), Y(y))


def xy(p):
    return (p[0].value, p[1].value)


def norm_of(p):
    return norm(*p)


def distance_of(a, b):
    return distance(a[0], a[1], b[0], b[1])


def midpoint_of(a, b):
    return midpoint(a[0], a[1], b[0], b[1])


def scale_of(p, k):
    return scale(p[0], p[1], k)


def nearest_of(target, points):
    return nearest(target[0], target[1], points)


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


def test_d2_a_point_is_an_x_and_a_y_and_results_are_pairs_of_them():
    assert not hasattr(geometry, "Point")
    x, y = X(1.0), Y(2.0)
    assert (x.value, y.value) == (1.0, 2.0)
    for result in (midpoint(x, y, x, y), scale(x, y, 1.0), nearest(x, y, [(x, y)])):
        assert isinstance(result, tuple)
        assert isinstance(result[0], X) and isinstance(result[1], Y)
    with pytest.raises(dataclasses.FrozenInstanceError):
        x.value = 3.0  # type: ignore[misc]
    with pytest.raises(dataclasses.FrozenInstanceError):
        y.value = 3.0  # type: ignore[misc]
