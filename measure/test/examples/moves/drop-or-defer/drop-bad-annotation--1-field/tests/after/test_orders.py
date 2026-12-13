import dataclasses
import pytest
from pkg.orders import Order, is_bulk

# The same requirements are tested on both sides below (R1).


@pytest.mark.parametrize(
    ("quantity", "expected"), [(101, True), (1000, True), (100, False), (99, False), (1, False), (0, False), (-500, False)]
)
def test_r1_is_bulk_is_a_quantity_over_100(quantity, expected):
    assert is_bulk(Order("bolt", quantity)) is expected


def test_r0_the_records_are_frozen():
    for record in (Order("bolt", 1),):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
