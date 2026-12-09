"""A child's money: three jars, and the notes they hold as claims or debts."""

from collections.abc import Iterable
from dataclasses import dataclass, replace

from bkz.strict.iou import iou
from bkz.strict.money import money
from bkz.strict.store import store


@dataclass(frozen=True)
class Claim:
    """Someone owes me."""

    debtor: str
    amount: money.Amount


@dataclass(frozen=True)
class Debt:
    """I owe someone."""

    creditor: str
    amount: money.Amount


def interpret(me: str, note: iou.IOU) -> Claim | Debt:
    """The one place a note's direction is checked."""
    if note.creditor == me:
        return Claim(note.debtor, note.amount.in_money())
    elif note.debtor == me:
        return Debt(note.creditor, note.amount.in_money())
    else:
        raise ValueError(f"{me} is not party to {note}")


@dataclass(frozen=True)
class Jars:
    spend: money.Amount
    save: money.Amount
    give: money.Amount


def buy(jars: Jars, item: store.Item, payment: money.Amount) -> Jars:
    """Paid from the spend jar alone; the change goes back in it."""
    if payment > jars.spend:
        raise ValueError(f"the spend jar holds {jars.spend}, not {payment}")
    change = store.pay(item, payment).in_money()
    return replace(jars, spend=jars.spend - payment + change)


def worth(jars: Jars, held: Iterable[Claim | Debt]) -> money.Purse:
    total = money.EMPTY + jars.spend + jars.save + jars.give
    for note in held:
        match note:
            case Claim():
                total += note.amount
            case Debt():
                total -= note.amount
    return total
