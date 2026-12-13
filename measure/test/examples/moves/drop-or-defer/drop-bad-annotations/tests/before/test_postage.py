import dataclasses
import pytest
from pkg.postage import Parcel, Rate, cost, total

# The same requirements are tested on both sides below (R1, R2).

RATE = Rate(per_kg=2.0, fragile_fee=0.5)


@pytest.mark.parametrize(
    ("weight_kg", "fragile", "expected"),
    [(3.0, False, 6.0), (3.0, True, 6.5), (0.0, False, 0.0), (0.0, True, 0.5), (1.5, True, 3.5)],
)
def test_r1_cost_is_the_weight_times_the_rate_plus_the_fee_when_fragile(weight_kg, fragile, expected):
    assert cost(Parcel(weight_kg, fragile), RATE) == expected


def test_r1_cost_uses_the_rate_given():
    assert cost(Parcel(2.0, True), Rate(per_kg=1.0, fragile_fee=4.0)) == 6.0


def test_r2_total_is_the_sum_of_the_costs():
    parcels = [Parcel(3.0, False), Parcel(3.0, True), Parcel(1.5, True)]
    assert total(parcels, RATE) == 6.0 + 6.5 + 3.5
    assert total(iter(parcels), RATE) == 16.0


def test_r2_total_of_none_is_zero():
    assert total([], RATE) == 0


def test_r0_the_records_are_frozen():
    for record in (Parcel(1.0, False), RATE):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
