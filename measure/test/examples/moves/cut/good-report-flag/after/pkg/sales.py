from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Sale:
    region: str
    amount: int


def html_report(sales: Sequence[Sale]) -> str:
    lines = ["<table>"]
    for sale in sales:
        lines.append(f"<tr><td>{sale.region}</td><td>{sale.amount}</td></tr>")
    total = sum(sale.amount for sale in sales)
    lines.append(f"<tr><th>Total</th><th>{total}</th></tr></table>")
    return "\n".join(lines)


def text_report(sales: Sequence[Sale]) -> str:
    lines = [f"{'Region':<10}{'Amount':>8}"]
    for sale in sales:
        lines.append(f"{sale.region:<10}{sale.amount:>8}")
    total = sum(sale.amount for sale in sales)
    lines.append(f"{'Total':<10}{total:>8}")
    return "\n".join(lines)


def dashboard(sales: Sequence[Sale]) -> str:
    return html_report(sales)


def console(sales: Sequence[Sale]) -> str:
    return text_report(sales)
