import toybank

from bkz.strict.money import money
from family import family


def test_birthday_money_is_banked():
    worth = money.EMPTY + money.Amount(2035, money.USD) + money.Amount(1000, money.JPY)
    assert family.save_birthday_money(toybank.Bank()) == (worth, 2000)
