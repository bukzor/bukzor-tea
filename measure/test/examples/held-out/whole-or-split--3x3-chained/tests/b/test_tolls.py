"""Tests of spec.md, through side b's API."""
from pkg.tolls import toll


import pytest

BASE = {0: 4, 1: 4, 2: 4, 3: 8, 4: 8, 5: 12, 9: 12}


@pytest.mark.parametrize("axles", sorted(BASE))
def test_R1_base_by_axles(axles):
    assert toll(axles, 12) == BASE[axles]


@pytest.mark.parametrize("hour, adjust", [
    (0, lambda p: p // 2), (5, lambda p: p // 2),
    (6, lambda p: p), (12, lambda p: p), (16, lambda p: p),
    (17, lambda p: p * 2), (23, lambda p: p * 2),
])
@pytest.mark.parametrize("axles", sorted(BASE))
def test_R2_hour_adjusts_base(axles, hour, adjust):
    assert toll(axles, hour) == adjust(BASE[axles])


def test_examples():
    assert toll(5, 5) == 6
    assert toll(3, 17) == 16
