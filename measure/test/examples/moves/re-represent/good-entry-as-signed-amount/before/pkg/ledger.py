from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    account: str
    debit: int
    credit: int

    def __post_init__(self) -> None:
        assert self.debit >= 0 and self.credit >= 0, self
        assert not (self.debit and self.credit), self


def balance(entries: Iterable[Entry], account: str) -> int:
    total = 0
    for entry in entries:
        if entry.account != account:
            continue
        if entry.debit:
            total -= entry.debit
        else:
            total += entry.credit
    return total


def reverse(entry: Entry) -> Entry:
    return Entry(entry.account, debit=entry.credit, credit=entry.debit)


def combine(first: Entry, second: Entry) -> Entry:
    net = first.credit - first.debit + second.credit - second.debit
    if net < 0:
        return Entry(first.account, debit=-net, credit=0)
    else:
        return Entry(first.account, debit=0, credit=net)


def describe(entry: Entry) -> str:
    if entry.debit:
        return f"{entry.account}: debit {entry.debit}"
    elif entry.credit:
        return f"{entry.account}: credit {entry.credit}"
    else:
        return f"{entry.account}: nil"
