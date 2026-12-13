"""Tests of spec.md, through side a's API."""
from pkg.greenhouse import water, light


def test_R1_water():
    assert water(25) == 1.5
    assert water(25.5) == 3.0
    assert water(0) == 1.5


def test_R2_light():
    assert light(11) == 14
    assert light(12) == 14
    assert light(10) == 0
    assert light(5) == 0
    assert light(4) == 6
    assert light(1) == 6


def test_differ_no_schedule():
    import pkg.greenhouse
    assert not hasattr(pkg.greenhouse, "schedule")
