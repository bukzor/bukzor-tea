from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    item: str
    quantity: int
    unit_price: int


@dataclass(frozen=True)
class Invoice:
    customer: str
    lines: tuple[Line, ...]
    discount_percent: int


def line_total(line: Line) -> int:
    return line.quantity * line.unit_price


def subtotal(invoice: Invoice) -> int:
    return sum(line_total(line) for line in invoice.lines)


def discount(invoice: Invoice) -> int:
    return subtotal(invoice) * invoice.discount_percent // 100


def tax(amount: int) -> int:
    return amount * 8 // 100


def total(invoice: Invoice) -> int:
    net = subtotal(invoice) - discount(invoice)
    return net + tax(net)


def summary(invoice: Invoice) -> str:
    owed = total(invoice)
    match len(invoice.lines):
        case 0:
            return f"{invoice.customer}: nothing owed"
        case 1:
            return f"{invoice.customer}: one line, {owed} owed"
        case count:
            return f"{invoice.customer}: {count} lines, {owed} owed"
