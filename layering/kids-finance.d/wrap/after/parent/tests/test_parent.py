from bkz.bindings.toybank import toybank
from bkz.strict.bank import bank
from bkz.strict.iou import iou
from bkz.strict.money import money
from bkz.strict.parent import parent

FIVE_HUNDRED = money.Coin.FIVE_HUNDRED.value_of()


def test_holding_money_is_owing_it():
    assert parent.hold_for("Dad", "Sam", FIVE_HUNDRED) == iou.write("Dad", "Sam", FIVE_HUNDRED)


def test_banking_it_is_a_request_answered_by_nobody_here():
    account = toybank.AccountNumber("0001")
    request = parent.bank_held(parent.hold_for("Dad", "Sam", FIVE_HUNDRED), account)
    assert request == bank.deposit(account, FIVE_HUNDRED)
