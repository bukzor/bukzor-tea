import dataclasses
import pytest
from pkg.orders import Order, label

# The same requirements are tested on both sides below (R1).


@pytest.mark.parametrize(
    ("item", "quantity", "expected"),
    [("bolt", 3, "3 x bolt"), ("bolt", 0, "0 x bolt"), ("bolt", -2, "-2 x bolt"), (" a b ", 12, "12 x  a b "), ("", 1, "1 x ")],
)
def test_r1_label_is_the_quantity_times_the_item(item, quantity, expected):
    assert label(Order(item, quantity)) == expected


def test_r0_the_records_are_frozen():
    for record in (Order("bolt", 1),):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
