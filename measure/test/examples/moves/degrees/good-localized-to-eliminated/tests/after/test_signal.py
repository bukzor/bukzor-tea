import pkg.signal as signal
import pytest
from pkg.signal import caution, describe, go, stop


# The side's interface, adapted: a light from its colour name.
def light(name):
    return name


# The same requirements are tested on both sides below (R1..R4).


@pytest.mark.parametrize(
    ("name", "is_stop", "is_go", "is_caution", "text"),
    [("red", True, False, False, "stop"), ("yellow", False, False, True, "slow down"), ("green", False, True, False, "go")],
)
def test_r1_r2_r3_r4_a_light_is_read_by_its_colour(name, is_stop, is_go, is_caution, text):
    assert stop(light(name)) is is_stop
    assert go(light(name)) is is_go
    assert caution(light(name)) is is_caution
    assert describe(light(name)) == text


def test_d2_there_is_no_light_class_or_colour_function():
    assert not hasattr(signal, "colour")
    assert not isinstance(signal.Light, type)


def test_d2_a_string_that_is_no_colour_is_not_rejected():
    assert (stop("blue"), go("blue"), caution("blue")) == (False, False, False)
    assert describe("blue") == "stop"
