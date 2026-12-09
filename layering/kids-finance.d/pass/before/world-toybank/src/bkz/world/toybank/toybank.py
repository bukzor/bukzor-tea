"""toybank's reference interpreter: performs the binding's requests on a real Bank."""

import toybank

from bkz.bindings.toybank import toybank as binding


def perform_open(bank: toybank.Bank, request: binding.OpenAccount) -> toybank.AccountNumber:
    return bank.open_account(request.holder, request.age, request.guardian)


def perform_deposit(bank: toybank.Bank, request: binding.Deposit) -> int:
    return bank.deposit(request.account, request.minor_units, request.currency)
