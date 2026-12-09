"""Money as a seven-year-old holds it: coins, bills, and the amount they make."""

from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum

CURRENCY = "JPY"


@dataclass(frozen=True, order=True)
class Amount:
    """A sum of money, never a count of coins."""

    yen: int

    def __add__(self, other: "Amount") -> "Amount":
        return Amount(self.yen + other.yen)

    def __sub__(self, other: "Amount") -> "Amount":
        return Amount(self.yen - other.yen)

    def __str__(self) -> str:
        return f"¥{self.yen}"


ZERO = Amount(0)


class Coin(Enum):
    """Opaque but for its value: a ten-yen coin is bigger than a fifty and worth less."""

    ONE = 1
    FIVE = 5
    TEN = 10
    FIFTY = 50
    HUNDRED = 100
    FIVE_HUNDRED = 500

    def value_of(self) -> Amount:
        return Amount(self.value)


class Bill(Enum):
    THOUSAND = 1000
    FIVE_THOUSAND = 5000
    TEN_THOUSAND = 10000

    def value_of(self) -> Amount:
        return Amount(self.value)


def total(pieces: Iterable[Coin | Bill]) -> Amount:
    return sum((piece.value_of() for piece in pieces), ZERO)
