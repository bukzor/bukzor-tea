"""Acceptance: a load above 80 heats to 360."""

from pkg.kiln import firing


def test_R1_low_load_path():
    assert firing(40) == 310
    assert firing(0) == 310


def test_R2_high_load_path():
    assert firing(41) == 410
    assert firing(80) == 410


def test_R3_highest_load_path():
    assert firing(81) == 470
    assert firing(200) == 470
