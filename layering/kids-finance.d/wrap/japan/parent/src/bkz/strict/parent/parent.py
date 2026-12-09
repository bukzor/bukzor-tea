"""A parent holds a child's money for them, and banks it with a guardian's authority."""

from bkz.bindings.toybank import toybank
from bkz.strict.bank import bank
from bkz.strict.iou import iou
from bkz.strict.money import money


def hold_for(me: str, kid: str, amount: money.Amount) -> iou.IOU:
    """ "Dad is holding my $5": the parent owes it back."""
    return iou.write(debtor=me, creditor=kid, amount=amount)


def open_savings(kid: str, age: int, guardian: bank.Guardian) -> toybank.OpenAccount:
    return bank.open_for_minor(kid, age, guardian)


def bank_held(note: iou.IOU, account: toybank.AccountNumber) -> toybank.Deposit:
    """Settles a note in full by depositing it to the child's account."""
    return bank.deposit(account, note.amount.in_money())
