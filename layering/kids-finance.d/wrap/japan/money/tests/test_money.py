from bkz.strict.money import money


def test_three_coins_are_not_three_yen():
    assert money.total([money.Coin.FIFTY, money.Coin.TEN, money.Coin.ONE]) == money.Amount(61)


def test_a_ten_is_worth_less_than_a_smaller_fifty():
    assert money.Coin.TEN.value_of() < money.Coin.FIFTY.value_of()


def test_amounts_print_as_money():
    assert str(money.total([money.Bill.THOUSAND, money.Coin.FIFTY])) == "¥1050"
