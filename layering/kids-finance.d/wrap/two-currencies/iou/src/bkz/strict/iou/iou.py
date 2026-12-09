"""A note that one person owes another a sum: "Dad is holding my $5"."""

from dataclasses import dataclass, replace

from bkz.strict.money import money


@dataclass(frozen=True, order=True)
class Sum:
    """What a note is for: iou's own type, so a change to money's Amount stops here."""

    _amount: money.Amount

    def in_money(self) -> money.Amount:
        return self._amount

    def __sub__(self, other: "Sum") -> "Sum":
        return Sum(self._amount - other._amount)

    def __str__(self) -> str:
        return str(self._amount)


@dataclass(frozen=True)
class IOU:
    debtor: str
    creditor: str
    amount: Sum


def write(debtor: str, creditor: str, amount: money.Amount) -> IOU:
    return IOU(debtor, creditor, Sum(amount))


def repay(note: IOU, payment: money.Amount) -> IOU | None:
    """What is still owed after a payment, or None once it is paid."""
    paid = Sum(payment)
    assert Sum(money.zero(payment.currency)) < paid <= note.amount, (payment, note)
    if paid == note.amount:
        return None
    else:
        return replace(note, amount=note.amount - paid)
