from bkz.bindings.toybank import toybank
from bkz.strict.bank import bank
from bkz.strict.money import money


def test_a_minor_account_is_signed_for():
    assert bank.open_for_minor("Sam", 7, bank.Guardian("Dad")) == toybank.OpenAccount("Sam", 7, "Dad")


def test_a_deposit_is_in_the_banks_terms():
    account = toybank.AccountNumber("0001")
    assert bank.deposit(account, money.Coin.FIVE_HUNDRED.value_of()) == toybank.Deposit(account, 500, "JPY")
