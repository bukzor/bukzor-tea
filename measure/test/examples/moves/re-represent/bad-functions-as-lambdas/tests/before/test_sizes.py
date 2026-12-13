import pytest

from pkg.sizes import price, tier


@pytest.mark.parametrize(
    ("weight", "size"),
    [(-1, "small"), (0, "small"), (0.99, "small"), (1, "medium"), (9.99, "medium"), (10, "large"), (500, "large")],
)
def test_r1_tier_by_weight(weight: float, size: str):
    assert tier(weight) == size


@pytest.mark.parametrize(
    ("weight", "base"),
    [(0.5, 4.0), (1, 9.0), (9.99, 9.0), (10, 20.0), (50, 20.0)],
)
def test_r2_price_by_tier_and_speed(weight: float, base: float):
    assert price(weight, False) == base
    assert price(weight, True) == base * 2
