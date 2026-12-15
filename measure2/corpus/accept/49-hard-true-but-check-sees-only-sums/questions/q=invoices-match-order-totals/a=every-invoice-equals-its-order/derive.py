#!/usr/bin/env -S python3 -I
"""Print result.json: the invoices whose amount differs from their order's total."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import money, source
from tally.out import emit

ORDERS, INVOICES = "f026dfc8:data/orders.csv", "f026dfc8:data/invoices.csv"
total = {o["order_id"]: o["total"] for o in source.records(ORDERS, {"total": money.dec})}
invoices = source.records(INVOICES, {"amount": money.dec})
mismatched = sorted(i["invoice_id"] for i in invoices if total.get(i["order_id"]) != i["amount"])
emit({"orders": len(total), "invoices": len(invoices),
      "orders_invoiced": len({i["order_id"] for i in invoices}),
      "mismatched": mismatched, "invoiced_total": sum(i["amount"] for i in invoices)})
