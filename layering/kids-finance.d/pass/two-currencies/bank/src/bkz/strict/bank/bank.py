"""The bank made nice: a minor's account needs a guardian's capability, and deposits are Amounts."""

from dataclasses import dataclass

from bkz.bindings.toybank import toybank
from bkz.strict.money import money


@dataclass(frozen=True)
class Guardian:
    """The authority to sign for a minor; the family hands it to a parent."""

    name: str


def open_for_minor(holder: str, age: int, guardian: Guardian) -> toybank.OpenAccount:
    return toybank.OpenAccount(holder, age, guardian.name)


def deposit(account: toybank.AccountNumber, amount: money.Amount) -> toybank.Deposit:
    return toybank.Deposit(account, amount.minor_units, amount.currency.code)
