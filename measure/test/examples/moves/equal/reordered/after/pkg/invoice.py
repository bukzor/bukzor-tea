from dataclasses import dataclass


def summary(invoice: Invoice) -> str:
    owed = total(invoice)
    count = len(invoice.lines)
    if count == 0:
        return f"{invoice.customer}: nothing owed"
    elif count == 1:
        return f"{invoice.customer}: one line, {owed} owed"
    else:
        return f"{invoice.customer}: {count} lines, {owed} owed"


def total(invoice: Invoice) -> int:
    net = subtotal(invoice) - discount(invoice)
    return net + tax(net)


def tax(amount: int) -> int:
    return amount * 8 // 100


def discount(invoice: Invoice) -> int:
    return subtotal(invoice) * invoice.discount_percent // 100


def subtotal(invoice: Invoice) -> int:
    return sum(line_total(line) for line in invoice.lines)


def line_total(line: Line) -> int:
    return line.quantity * line.unit_price


@dataclass(frozen=True)
class Invoice:
    customer: str
    lines: tuple[Line, ...]
    discount_percent: int


@dataclass(frozen=True)
class Line:
    item: str
    quantity: int
    unit_price: int
