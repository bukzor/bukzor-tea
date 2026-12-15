"""Money: exact decimals, rounding to the cent, and rates by day."""
import bisect
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def dec(text):
    """A decimal amount as written."""
    return Decimal(text.strip())


def cents(x):
    """`x` rounded to the cent, half up."""
    return Decimal(x).quantize(CENT, rounding=ROUND_HALF_UP)


class Rates:
    """A rate for each day that has one; a day without takes the latest earlier rate."""

    def __init__(self, pairs):
        pairs = sorted(pairs)
        self.days = [d for d, _ in pairs]
        self.values = [v for _, v in pairs]

    def on(self, d):
        i = bisect.bisect_right(self.days, d) - 1
        if i < 0:
            raise KeyError(f"no rate on or before {d}")
        return self.values[i]
