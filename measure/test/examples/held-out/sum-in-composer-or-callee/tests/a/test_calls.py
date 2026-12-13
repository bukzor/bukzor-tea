"""Tests of spec.md, through side a's API."""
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


def test_differ_with_connection():
    from pkg.calls import with_connection
    assert with_connection(30, 1) == 40
    assert with_connection(30, 2) == 80
    assert with_connection(0, 0) == 10
