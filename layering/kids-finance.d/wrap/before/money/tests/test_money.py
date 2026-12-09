from bkz.strict.money import money


def test_three_coins_are_not_75_cents():
    assert money.total([money.Coin.QUARTER, money.Coin.DIME, money.Coin.PENNY]) == money.Amount(36)


def test_a_nickel_is_worth_less_than_a_dime():
    assert money.Coin.NICKEL.value_of() < money.Coin.DIME.value_of()


def test_amounts_print_as_money():
    assert str(money.total([money.Bill.FIVE, money.Coin.QUARTER])) == "$5.25"
