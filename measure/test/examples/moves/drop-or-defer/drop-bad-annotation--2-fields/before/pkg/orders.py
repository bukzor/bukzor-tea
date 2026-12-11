from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    item: str
    quantity: int


def label(order: Order) -> str:
    return f"{order.quantity} x {order.item}"
