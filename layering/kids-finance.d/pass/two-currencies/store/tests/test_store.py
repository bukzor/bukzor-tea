import pytest

from bkz.strict.money import money
from bkz.strict.store import store

GUM = store.Item("gum", money.Amount(75, money.USD))


def test_change_is_payment_less_price():
    assert store.pay(GUM, money.Bill.ONE.value_of()) == money.Amount(25, money.USD)


def test_short_payment_is_refused():
    with pytest.raises(ValueError, match="short"):
        store.pay(GUM, money.total([money.Coin.QUARTER, money.Coin.QUARTER]))
