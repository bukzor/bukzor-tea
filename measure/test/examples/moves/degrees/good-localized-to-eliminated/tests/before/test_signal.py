import dataclasses
import pytest
from pkg.signal import Light, caution, colour, describe, go, stop

# The side's interface, adapted: a light from its colour name.
LIGHTS = {"red": (True, False, False), "yellow": (False, True, False), "green": (False, False, True)}


def light(name):
    return Light(*LIGHTS[name])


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


@pytest.mark.parametrize("name", ["red", "yellow", "green"])
def test_d1_colour_is_the_one_lit(name):
    assert colour(light(name)) == name


@pytest.mark.parametrize(
    "lit",
    [(False, False, False), (True, True, False), (True, False, True), (False, True, True), (True, True, True)],
)
@pytest.mark.parametrize("read", [stop, go, caution, describe, colour])
def test_d1_a_light_without_exactly_one_lit_cannot_be_read(read, lit):
    with pytest.raises(ValueError):
        read(Light(*lit))


def test_d1_light_is_frozen():
    for record in (light("red"),):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
