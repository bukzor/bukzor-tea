from pytest import approx

from pkg.thermo import Celsius, Fahrenheit, boils, freezes, label_celsius, label_fahrenheit, to_celsius


def test_r1_fahrenheit_converts_to_celsius():
    assert to_celsius(Fahrenheit(32)).degrees == approx(0)
    assert to_celsius(Fahrenheit(212)).degrees == approx(100)
    assert to_celsius(Fahrenheit(-40)).degrees == approx(-40)


def test_r2_boils_at_100_c_inclusive():
    assert boils(Celsius(100))
    assert boils(Celsius(150))
    assert not boils(Celsius(99.9))


def test_r2_boils_at_212_f_inclusive():
    assert boils(to_celsius(Fahrenheit(212)))
    assert not boils(to_celsius(Fahrenheit(211.9)))


def test_r3_freezes_at_0_c_inclusive():
    assert freezes(Celsius(0))
    assert freezes(Celsius(-5))
    assert not freezes(Celsius(0.1))


def test_r3_freezes_at_32_f_inclusive():
    assert freezes(to_celsius(Fahrenheit(32)))
    assert not freezes(to_celsius(Fahrenheit(32.1)))


def test_r4_label_is_whole_degrees_and_unit():
    assert label_celsius(Celsius(21.6)) == "22 C"
    assert label_fahrenheit(Fahrenheit(72)) == "72 F"
    assert label_celsius(Celsius(-3.2)) == "-3 C"


def test_differs_the_unit_is_the_type():
    assert Celsius(1) != Fahrenheit(1)
