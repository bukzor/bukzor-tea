import pkg.chores as chores
import pytest
from pkg.chores import celsius, shout

# The same requirements are tested on both sides below (R1, R2).


@pytest.mark.parametrize(("fahrenheit", "expected"), [(212.0, 100.0), (32.0, 0.0), (-40.0, -40.0), (50.0, 10.0)])
def test_r1_fahrenheit_to_celsius(fahrenheit, expected):
    assert celsius(fahrenheit) == expected


@pytest.mark.parametrize(("text", "expected"), [("hi", "HI!"), ("", "!"), ("Fire in 3b", "FIRE IN 3B!"), ("A!", "A!!")])
def test_r2_shout_is_the_upper_case_text_and_a_bang(text, expected):
    assert shout(text) == expected


def test_d2_there_is_no_prepare():
    assert not hasattr(chores, "prepare")
