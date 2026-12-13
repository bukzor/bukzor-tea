import dataclasses
import pytest
from pkg.signal import Light, caution, colour, describe, go, stop

# The same requirements are tested on both sides below (R1..R4).

RED, YELLOW, GREEN = (True, False, False), (False, True, False), (False, False, True)
CASES = [  # a valid light (exactly one lit), stop, go, caution, describe
    (RED, True, False, False, "stop"),
    (YELLOW, False, False, True, "slow down"),
    (GREEN, False, True, False, "go"),
]


@pytest.mark.parametrize(("lit", "is_stop", "is_go", "is_caution", "text"), CASES)
def test_r1_r2_r3_r4_a_light_with_one_colour_lit_is_read_by_that_colour(lit, is_stop, is_go, is_caution, text):
    light = Light(*lit)
    assert stop(light) is is_stop
    assert go(light) is is_go
    assert caution(light) is is_caution
    assert describe(light) == text



@pytest.mark.parametrize(
    "lit",
    [(False, False, False), (True, True, False), (True, False, True), (False, True, True), (True, True, True)],
)
@pytest.mark.parametrize("read", [stop, go, caution, describe, colour])
def test_d2_a_light_without_exactly_one_lit_is_built_but_cannot_be_read(read, lit):
    light = Light(*lit)
    with pytest.raises(ValueError):
        read(light)


@pytest.mark.parametrize(
    ("lit", "name"), [((True, False, False), "red"), ((False, True, False), "yellow"), ((False, False, True), "green")]
)
def test_d2_colour_is_the_one_lit(lit, name):
    assert colour(Light(*lit)) == name


def test_r0_the_records_are_frozen():
    for record in (Light(*RED),):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
