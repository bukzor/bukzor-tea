import pytest

from pkg.signal import GREEN, RED, YELLOW, Light, advance, describe, may_go


def test_r1_lights_advance_in_a_cycle():
    assert advance(RED) == GREEN
    assert advance(GREEN) == YELLOW
    assert advance(YELLOW) == RED


def test_r2_only_green_may_go():
    assert may_go(GREEN)
    assert not may_go(RED)
    assert not may_go(YELLOW)


def test_r3_describe():
    assert describe(RED) == "stop"
    assert describe(YELLOW) == "slow down"
    assert describe(GREEN) == "go"


def test_differs_a_light_has_exactly_one_lamp_lit():
    assert RED == Light(red=True, yellow=False, green=False)
    with pytest.raises(AssertionError):
        Light(red=False, yellow=False, green=False)
    with pytest.raises(AssertionError):
        Light(red=True, yellow=True, green=False)
