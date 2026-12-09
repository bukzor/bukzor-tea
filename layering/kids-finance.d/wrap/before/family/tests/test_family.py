import toybank

from bkz.strict.money import money
from family import family


def test_birthday_money_is_banked():
    assert family.save_birthday_money(toybank.Bank()) == (money.Amount(2035), 2000)
