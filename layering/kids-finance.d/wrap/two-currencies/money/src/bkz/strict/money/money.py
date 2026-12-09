"""Money as a seven-year-old holds it: coins, bills, and the amount they make, in one currency or another."""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True)
class Currency:
    code: str
    symbol: str
    minor_per_major: int


USD = Currency("USD", "$", 100)
JPY = Currency("JPY", "¥", 1)


class CurrencyMismatch(ValueError):
    """Dollars and yen don't add up, and neither is more than the other."""


@dataclass(frozen=True)
class Amount:
    """A sum of money in one currency, never a count of coins."""

    minor_units: int
    currency: Currency

    def _same(self, other: "Amount") -> int:
        if other.currency != self.currency:
            raise CurrencyMismatch(f"{self} and {other} are in different currencies")
        return other.minor_units

    def __add__(self, other: "Amount") -> "Amount":
        return Amount(self.minor_units + self._same(other), self.currency)

    def __sub__(self, other: "Amount") -> "Amount":
        return Amount(self.minor_units - self._same(other), self.currency)

    def __lt__(self, other: "Amount") -> bool:
        return self.minor_units < self._same(other)

    def __le__(self, other: "Amount") -> bool:
        return self.minor_units <= self._same(other)

    def __gt__(self, other: "Amount") -> bool:
        return self.minor_units > self._same(other)

    def __ge__(self, other: "Amount") -> bool:
        return self.minor_units >= self._same(other)

    def __str__(self) -> str:
        scale = self.currency.minor_per_major
        if scale == 1:
            return f"{self.currency.symbol}{self.minor_units}"
        major, minor = divmod(self.minor_units, scale)
        return f"{self.currency.symbol}{major}.{str(minor).zfill(len(str(scale)) - 1)}"


def zero(currency: Currency) -> Amount:
    return Amount(0, currency)


@dataclass(frozen=True)
class Purse:
    """Money in several currencies at once: each counted apart, never added to another."""

    amounts: Mapping[Currency, Amount]

    def __add__(self, amount: Amount) -> "Purse":
        held = self.amounts.get(amount.currency, zero(amount.currency))
        return Purse({**self.amounts, amount.currency: held + amount})

    def __sub__(self, amount: Amount) -> "Purse":
        held = self.amounts.get(amount.currency, zero(amount.currency))
        return Purse({**self.amounts, amount.currency: held - amount})

    def __str__(self) -> str:
        return " and ".join(str(amount) for amount in self.amounts.values())


EMPTY = Purse({})


class Coin(Enum):
    """Opaque but for its value: a nickel is bigger than a dime and worth less."""

    PENNY = 1
    NICKEL = 5
    DIME = 10
    QUARTER = 25

    def value_of(self) -> Amount:
        return Amount(self.value, USD)


class Bill(Enum):
    ONE = 100
    FIVE = 500
    TEN = 1000
    TWENTY = 2000

    def value_of(self) -> Amount:
        return Amount(self.value, USD)


def total(pieces: Iterable[Coin | Bill]) -> Amount:
    return sum((piece.value_of() for piece in pieces), zero(USD))
