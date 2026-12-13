"""Tests of spec.md, through side b's API."""
from pkg.tolls import toll


def test_R1_base_by_axles():
    assert toll(2, 12) == 4
    assert toll(3, 12) == 8
    assert toll(1, 12) == 4


def test_R2_early_hours_halve():
    assert toll(2, 5) == 2
    assert toll(3, 5) == 4
    assert toll(3, 0) == 4


def test_R2_boundary_hour_six_is_unchanged():
    assert toll(2, 6) == 4
    assert toll(3, 6) == 8


def test_differ_steps():
    from pkg.tolls import base, adjusted
    assert (base(2), base(3)) == (4, 8)
    assert adjusted(8, 5) == 4
    assert adjusted(8, 6) == 8
    assert adjusted(7, 0) == 3
