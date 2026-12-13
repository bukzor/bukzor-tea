"""Tests of spec.md, through side b's API."""
from pkg.calls import charge, usage


def test_R1_usage():
    assert usage(10) == 30
    assert usage(0) == 0
    assert usage(99) == 297
    assert usage(100) == 300
    assert usage(101) == 300


def test_R2_R3_charge_adds_connection_to_usage():
    assert charge(10, 1) == 40
    assert charge(10, 2) == 80
    assert charge(10, 0) == 40
    assert charge(101, 1) == 310
    assert charge(101, 2) == 350
    assert charge(100, 1) == 310
    assert charge(0, 2) == 50


def test_differ_connection():
    from pkg.calls import connection
    assert connection(1) == 10
    assert connection(0) == 10
    assert connection(2) == 50
