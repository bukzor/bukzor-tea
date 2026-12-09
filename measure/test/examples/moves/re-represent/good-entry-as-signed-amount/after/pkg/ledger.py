from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    account: str
    amount: int


def balance(entries: Iterable[Entry], account: str) -> int:
    return sum(entry.amount for entry in entries if entry.account == account)


def reverse(entry: Entry) -> Entry:
    return Entry(entry.account, -entry.amount)


def combine(first: Entry, second: Entry) -> Entry:
    return Entry(first.account, first.amount + second.amount)


def describe(entry: Entry) -> str:
    if entry.amount < 0:
        return f"{entry.account}: debit {-entry.amount}"
    elif entry.amount > 0:
        return f"{entry.account}: credit {entry.amount}"
    else:
        return f"{entry.account}: nil"
