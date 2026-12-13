"""Tests of spec.md, through side a's API."""
from pkg.chores import bulletin, ticker, headline


def test_R1_bulletin():
    assert bulletin(212, "hi") == "HI! 100C"
    assert bulletin(32, "x") == "X! 0C"


def test_R2_ticker():
    assert ticker(212, "hi") == "100.0C | HI!"


def test_R3_headline():
    assert headline(212, "hi") == "HI! (100 degrees)"


def test_R4_rounding_sign_and_case():
    assert bulletin(100, "Hi") == "HI! 38C"
    assert ticker(100, "Hi") == "37.8C | HI!"
    assert headline(100, "Hi") == "HI! (38 degrees)"
    assert bulletin(-40, "cold") == "COLD! -40C"
    assert ticker(-40, "cold") == "-40.0C | COLD!"


def test_differ_helpers():
    from pkg.chores import celsius, shout
    assert celsius(212) == 100
    assert celsius(-40) == -40
    assert shout("hi") == "HI!"
