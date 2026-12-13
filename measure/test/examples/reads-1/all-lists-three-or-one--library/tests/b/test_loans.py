"""Tests of spec.md, through side b's API."""
from pkg.loans import late_fee, replacement, penalty


def test_R1_late_fee():
    assert late_fee(14) == 0.5
    assert late_fee(15) == 2.5


def test_R2_replacement():
    assert replacement(300) == 12.0
    assert replacement(301) == 20.0


def test_R3_penalty_is_the_sum():
    assert penalty(14, 300) == 12.5
    assert penalty(15, 300) == 14.5
    assert penalty(14, 301) == 20.5
    assert penalty(15, 301) == 22.5


def test_differ_all():
    import pkg.loans
    assert pkg.loans.__all__ == ["late_fee", "replacement", "penalty"]
