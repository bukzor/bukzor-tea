"""The stock sheet as CSV, for the shop's printer."""

import csv
import io

from .inventory import shelf_order
from .items import Item
from .labels import shelf, shopping_line

HEADER = ("name", "shelf label", "shopping", "allergens")


def rows(stock: list[Item]) -> list[tuple[str, ...]]:
    return [
        (i.name, shelf(i), shopping_line(i), ";".join(sorted(i.allergens)))
        for i in shelf_order(stock)
    ]


def to_csv(stock: list[Item]) -> str:
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(HEADER)
    writer.writerows(rows(stock))
    return out.getvalue()
