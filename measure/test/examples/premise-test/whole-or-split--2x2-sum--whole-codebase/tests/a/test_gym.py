"""Tests of spec.md, through side a's API."""
from pkg.gym import dues


def test_R1_tier_by_visits():
    assert dues(12, 2) == 18
    assert dues(13, 2) == 30
    assert dues(0, 2) == 18


def test_R2_joining_fee_in_first_month():
    assert dues(0, 1) == 18 + 15
    assert dues(0, 0) == 18 + 15
    assert dues(0, 2) == 18


def test_R3_sum():
    assert dues(12, 1) == 33
    assert dues(13, 1) == 45
