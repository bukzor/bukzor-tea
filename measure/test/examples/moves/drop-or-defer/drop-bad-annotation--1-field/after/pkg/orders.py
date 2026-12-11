from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    item: str
    quantity: int


def is_bulk(order) -> bool:
    return order.quantity > 100
