"""Money as a seven-year-old holds it: coins, bills, and the amount they make."""

from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum

CURRENCY = "USD"


@dataclass(frozen=True, order=True)
class Amount:
    """A sum of money, never a count of coins."""

    cents: int

    def __add__(self, other: "Amount") -> "Amount":
        return Amount(self.cents + other.cents)

    def __sub__(self, other: "Amount") -> "Amount":
        return Amount(self.cents - other.cents)

    def __str__(self) -> str:
        return f"${self.cents // 100}.{self.cents % 100:02}"


ZERO = Amount(0)


class Coin(Enum):
    """Opaque but for its value: a nickel is bigger than a dime and worth less."""

    PENNY = 1
    NICKEL = 5
    DIME = 10
    QUARTER = 25

    def value_of(self) -> Amount:
        return Amount(self.value)


class Bill(Enum):
    ONE = 100
    FIVE = 500
    TEN = 1000
    TWENTY = 2000

    def value_of(self) -> Amount:
        return Amount(self.value)


def total(pieces: Iterable[Coin | Bill]) -> Amount:
    return sum((piece.value_of() for piece in pieces), ZERO)
