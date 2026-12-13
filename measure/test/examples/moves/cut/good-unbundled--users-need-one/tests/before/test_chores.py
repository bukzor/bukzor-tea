import pkg.chores as chores
import pytest
from pkg.chores import alarm, forecast, prepare


# The side's interface, adapted: each chore alone.
def celsius(fahrenheit):
    return prepare(fahrenheit, "")[0]


def shout(text):
    return prepare(0.0, text)[1]


# The same requirements are tested on both sides below (R1..R4).


@pytest.mark.parametrize(("fahrenheit", "expected"), [(212.0, 100.0), (32.0, 0.0), (-40.0, -40.0), (50.0, 10.0)])
def test_r1_fahrenheit_to_celsius(fahrenheit, expected):
    assert celsius(fahrenheit) == expected


@pytest.mark.parametrize(("text", "expected"), [("hi", "HI!"), ("", "!"), ("Fire in 3b", "FIRE IN 3B!"), ("A!", "A!!")])
def test_r2_shout_is_the_upper_case_text_and_a_bang(text, expected):
    assert shout(text) == expected


@pytest.mark.parametrize(
    ("fahrenheit", "expected"),
    [(212.0, "100 degrees"), (32.0, "0 degrees"), (100.0, "38 degrees"), (-40.0, "-40 degrees"), (50.0, "10 degrees")],
)
def test_r3_forecast_is_the_celsius_to_no_decimals_and_degrees(fahrenheit, expected):
    assert forecast(fahrenheit) == expected


def test_r4_alarm_shouts_a_fire_in_the_room():
    assert alarm("kitchen") == "FIRE IN THE KITCHEN!"
    assert alarm("") == "FIRE IN THE !"


def test_d1_prepare_returns_both_as_a_tuple_and_there_is_no_celsius_or_shout():
    assert prepare(212.0, "hi") == (100.0, "HI!")
    assert not hasattr(chores, "celsius")
    assert not hasattr(chores, "shout")
