from dataclasses import dataclass


@dataclass
class Order:
    quantity: int
    distance: int


def delivery(order: Order) -> int:
    if order.quantity > 3:
        packing = 5
    else:
        packing = 2
    if order.distance > 100:
        carriage = 12
    else:
        carriage = 4
    return packing + carriage
