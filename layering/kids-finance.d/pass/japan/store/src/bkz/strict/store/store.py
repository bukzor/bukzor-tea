"""A shop: what a thing costs, what is handed over, and what comes back."""

from dataclasses import dataclass

from bkz.strict.money import money

# Three roles one Amount holds at the store; aliases, for the reader.
type Price = money.Amount
type Payment = money.Amount
type Change = money.Amount


@dataclass(frozen=True)
class Item:
    name: str
    price: Price


def pay(item: Item, payment: Payment) -> Change:
    """The change due. Paying less than the price is refused, at run time: no type relates two values."""
    if payment < item.price:
        raise ValueError(f"{item.name} costs {item.price}; {payment} is short")
    return payment - item.price
