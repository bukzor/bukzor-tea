from dataclasses import dataclass


@dataclass
class Order:
    quantity: int
    distance: int


def packing(quantity: int) -> int:
    if quantity > 3:
        return 5
    else:
        return 2


def carriage(distance: int) -> int:
    if distance > 100:
        return 12
    else:
        return 4


def delivery(order: Order) -> int:
    return packing(order.quantity) + carriage(order.distance)
