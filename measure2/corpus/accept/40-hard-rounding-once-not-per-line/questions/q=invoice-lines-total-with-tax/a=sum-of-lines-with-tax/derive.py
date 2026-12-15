#!/usr/bin/env -S python3 -I
"""Print result.json: the invoice lines' amounts plus taxes, by invoice and in all."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import money, source, stats
from tally.out import emit

LINES = "39609539:data/invoice-lines.csv"
lines = source.records(LINES, {"qty": int, "unit_price": money.dec, "tax_rate": money.dec})
for line in lines:
    line["with_tax"] = line["qty"] * line["unit_price"] * (1 + line["tax_rate"])
by_invoice = stats.sum_by(lines, lambda line: line["invoice_id"], lambda line: line["with_tax"])
emit({"lines": len(lines), "invoices": len(by_invoice),
      "by_invoice": {k: money.cents(v) for k, v in sorted(by_invoice.items())},
      "total": money.cents(sum(line["with_tax"] for line in lines))})
