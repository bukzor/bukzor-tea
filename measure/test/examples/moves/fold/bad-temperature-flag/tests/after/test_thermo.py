from pytest import approx

from pkg.thermo import Temperature, boils, freezes, label, to_celsius


def test_r1_fahrenheit_converts_to_celsius():
    for fahrenheit, celsius in [(32, 0), (212, 100), (-40, -40)]:
        converted = to_celsius(Temperature(fahrenheit, True))
        assert converted.degrees == approx(celsius)
        assert converted.fahrenheit is False


def test_r2_boils_at_100_c_inclusive():
    assert boils(Temperature(100, False))
    assert boils(Temperature(150, False))
    assert not boils(Temperature(99.9, False))


def test_r2_boils_at_212_f_inclusive():
    assert boils(Temperature(212, True))
    assert not boils(Temperature(211.9, True))


def test_r3_freezes_at_0_c_inclusive():
    assert freezes(Temperature(0, False))
    assert freezes(Temperature(-5, False))
    assert not freezes(Temperature(0.1, False))


def test_r3_freezes_at_32_f_inclusive():
    assert freezes(Temperature(32, True))
    assert not freezes(Temperature(32.1, True))


def test_r4_label_is_whole_degrees_and_unit():
    assert label(Temperature(21.6, False)) == "22 C"
    assert label(Temperature(72, True)) == "72 F"
    assert label(Temperature(-3.2, False)) == "-3 C"


def test_differs_celsius_converts_to_itself():
    celsius = Temperature(37, False)
    assert to_celsius(celsius) == celsius
