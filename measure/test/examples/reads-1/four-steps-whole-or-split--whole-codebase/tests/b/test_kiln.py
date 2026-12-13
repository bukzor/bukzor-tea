"""Tests of spec.md, through side b's API."""
from pkg.kiln import firing


def test_R1_low_load_path():
    assert firing(40) == 310
    assert firing(0) == 310


def test_R2_high_load_path():
    assert firing(41) == 410
    assert firing(100) == 410
