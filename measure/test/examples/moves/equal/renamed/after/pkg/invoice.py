from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    count: int
    price: int


@dataclass(frozen=True)
class Bill:
    payer: str
    items: tuple[Item, ...]
    rebate_percent: int


def item_cost(item: Item) -> int:
    return item.count * item.price


def gross(bill: Bill) -> int:
    return sum(item_cost(item) for item in bill.items)


def rebate(bill: Bill) -> int:
    return gross(bill) * bill.rebate_percent // 100


def levy(amount: int) -> int:
    return amount * 8 // 100


def amount_due(bill: Bill) -> int:
    base = gross(bill) - rebate(bill)
    return base + levy(base)


def headline(bill: Bill) -> str:
    n = len(bill.items)
    due = amount_due(bill)
    if n == 0:
        return f"{bill.payer}: nothing owed"
    elif n == 1:
        return f"{bill.payer}: one line, {due} owed"
    else:
        return f"{bill.payer}: {n} lines, {due} owed"
