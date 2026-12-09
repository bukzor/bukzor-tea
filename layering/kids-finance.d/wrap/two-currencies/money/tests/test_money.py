import pytest

from bkz.strict.money import money

GRANDMAS_BILL = money.Amount(1000, money.JPY)


def test_three_coins_are_not_75_cents():
    assert money.total([money.Coin.QUARTER, money.Coin.DIME, money.Coin.PENNY]) == money.Amount(36, money.USD)


def test_a_nickel_is_worth_less_than_a_dime():
    assert money.Coin.NICKEL.value_of() < money.Coin.DIME.value_of()


def test_amounts_print_as_money():
    assert str(money.total([money.Bill.FIVE, money.Coin.QUARTER])) == "$5.25"
    assert str(GRANDMAS_BILL) == "¥1000"


def test_dollars_and_yen_do_not_add_up():
    with pytest.raises(money.CurrencyMismatch):
        _ = money.Bill.ONE.value_of() + GRANDMAS_BILL


def test_neither_is_more_than_the_other():
    with pytest.raises(money.CurrencyMismatch):
        _ = money.Bill.ONE.value_of() < GRANDMAS_BILL


def test_a_purse_counts_each_currency_apart():
    purse = money.EMPTY + money.Bill.FIVE.value_of() + GRANDMAS_BILL - money.Bill.ONE.value_of()
    assert purse == money.Purse({money.USD: money.Amount(400, money.USD), money.JPY: GRANDMAS_BILL})
    assert str(purse) == "$4.00 and ¥1000"
