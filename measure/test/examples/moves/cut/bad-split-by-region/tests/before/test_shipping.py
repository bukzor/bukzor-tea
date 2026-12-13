import pytest
from pkg.shipping import shipping

# (weight in kg, band base) at each band and each edge of the bands.
BANDS = [
    (-1.0, 3),
    (0.0, 3),
    (0.5, 3),
    (0.99, 3),
    (1.0, 6),
    (4.99, 6),
    (5.0, 12),
    (19.99, 12),
    (20.0, 30),
    (100.0, 30),
]
RATES = [("domestic", 1.0), ("europe", 2.5), ("world", 4.0)]


@pytest.mark.parametrize(("zone", "rate"), RATES)
@pytest.mark.parametrize(("weight", "base"), BANDS)
def test_r1_r2_r3_price_is_the_zones_rate_times_the_weight_bands_base(zone, rate, weight, base):
    assert shipping(zone, weight) == rate * base


def test_r1_an_unknown_zone_is_priced_as_world():
    assert shipping("moon", 0.5) == shipping("world", 0.5) == 12.0
    assert shipping("", 25.0) == shipping("world", 25.0) == 120.0
