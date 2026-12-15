#!/usr/bin/env -S python3 -I
"""Print result.json: the 2026 order totals by the region of the ordering customer."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bisect
from collections import defaultdict

from tally import money, source, stats
from tally.out import emit

CUSTOMERS, ORDERS = "4cd764ad:data/customers.csv", "4cd764ad:data/orders.csv"
customers = source.records(CUSTOMERS)

history = defaultdict(list)
for c in sorted(customers, key=lambda c: c["valid_from"]):
    history[c["customer_id"]].append((c["valid_from"], c["region"]))


def region(customer, day):
    froms = [f for f, _ in history[customer]]
    return history[customer][bisect.bisect_right(froms, day) - 1][1]


orders = [o for o in source.records(ORDERS, {"amount": money.dec}) if o["ordered_on"][:4] == "2026"]
totals = stats.sum_by(orders, lambda o: region(o["customer_id"], o["ordered_on"]), lambda o: o["amount"])
emit({"orders": len(orders), "by_region": dict(sorted(totals.items())), "west": totals["West"],
      "west_orders": sum(region(o["customer_id"], o["ordered_on"]) == "West" for o in orders)})
