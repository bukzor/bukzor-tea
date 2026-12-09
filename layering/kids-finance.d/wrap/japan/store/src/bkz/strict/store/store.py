"""A shop: what a thing costs, what is handed over, and what comes back."""

from dataclasses import dataclass

from bkz.strict.money import money


@dataclass(frozen=True, order=True)
class _Sum:
    """An Amount in one of three roles at the store, each a type of the store's own, so a
    change to money's Amount stops here."""

    _amount: money.Amount

    def __str__(self) -> str:
        return str(self._amount)


class Payment(_Sum):
    pass


class Change(_Sum):
    def in_money(self) -> money.Amount:
        return self._amount


class Price(_Sum):
    def change_from(self, payment: Payment) -> Change:
        """Paying less than the price is refused, at run time: no type relates two values."""
        if payment._amount < self._amount:
            raise ValueError(f"{payment} is short of {self}")
        return Change(payment._amount - self._amount)


@dataclass(frozen=True)
class Item:
    name: str
    price: Price


def item(name: str, price: money.Amount) -> Item:
    return Item(name, Price(price))


def pay(item: Item, payment: money.Amount) -> Change:
    return item.price.change_from(Payment(payment))
