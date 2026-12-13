"""Acceptance: cooling at or below 320 adds 50."""

from pkg.kiln import firing


def test_R1_low_load_path():
    assert firing(40) == 315
    assert firing(0) == 315


def test_R2_high_load_path():
    assert firing(41) == 410
    assert firing(100) == 410
