import pytest

from bkz.strict.money import money
from bkz.strict.store import store

GUM = store.Item("gum", money.Amount(75))


def test_change_is_payment_less_price():
    assert store.pay(GUM, money.Coin.HUNDRED.value_of()) == money.Amount(25)


def test_short_payment_is_refused():
    with pytest.raises(ValueError, match="short"):
        store.pay(GUM, money.total([money.Coin.FIFTY, money.Coin.TEN]))
