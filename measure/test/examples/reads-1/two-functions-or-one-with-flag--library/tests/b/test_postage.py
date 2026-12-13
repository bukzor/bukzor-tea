"""Tests of spec.md, through side b's API."""
from pkg import postage as _postage


def letter(grams):
    return _postage.postage(grams, False)


def parcel(grams):
    return _postage.postage(grams, True)

import pytest


@pytest.mark.parametrize("grams, expected", [(0, 50), (10, 70), (100, 250)])
def test_R1_letter(grams, expected):
    assert letter(grams) == expected


@pytest.mark.parametrize("grams, expected", [(0, 90), (10, 120), (100, 390)])
def test_R2_parcel(grams, expected):
    assert parcel(grams) == expected
