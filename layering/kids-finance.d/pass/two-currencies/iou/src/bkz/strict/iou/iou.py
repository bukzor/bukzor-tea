"""A note that one person owes another a sum: "Dad is holding my $5"."""

from dataclasses import dataclass, replace

from bkz.strict.money import money


@dataclass(frozen=True)
class IOU:
    debtor: str
    creditor: str
    amount: money.Amount


def repay(note: IOU, payment: money.Amount) -> IOU | None:
    """What is still owed after a payment, or None once it is paid."""
    assert money.zero(payment.currency) < payment <= note.amount, (payment, note)
    if payment == note.amount:
        return None
    else:
        return replace(note, amount=note.amount - payment)
