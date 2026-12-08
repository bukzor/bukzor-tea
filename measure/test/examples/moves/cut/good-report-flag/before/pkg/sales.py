from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Sale:
    region: str
    amount: int


def report(sales: Sequence[Sale], html: bool) -> str:
    lines = ["<table>" if html else f"{'Region':<10}{'Amount':>8}"]
    for sale in sales:
        if html:
            lines.append(f"<tr><td>{sale.region}</td><td>{sale.amount}</td></tr>")
        else:
            lines.append(f"{sale.region:<10}{sale.amount:>8}")
    total = sum(sale.amount for sale in sales)
    if html:
        lines.append(f"<tr><th>Total</th><th>{total}</th></tr></table>")
    else:
        lines.append(f"{'Total':<10}{total:>8}")
    return "\n".join(lines)


def dashboard(sales: Sequence[Sale]) -> str:
    return report(sales, html=True)


def console(sales: Sequence[Sale]) -> str:
    return report(sales, html=False)
