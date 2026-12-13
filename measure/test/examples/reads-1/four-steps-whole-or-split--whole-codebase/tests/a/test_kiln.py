"""Tests of spec.md, through side a's API."""
from pkg.kiln import firing


def test_R1_low_load_path():
    assert firing(40) == 310
    assert firing(0) == 310


def test_R2_high_load_path():
    assert firing(41) == 410
    assert firing(100) == 410


def test_differ_steps():
    from pkg.kiln import heat, soak, cool, finish
    assert (heat(40), heat(41)) == (240, 300)
    assert (soak(280), soak(281)) == (295, 311)
    assert (cool(320), cool(321)) == (365, 381)
    assert (finish(370), finish(371)) == (380, 391)
