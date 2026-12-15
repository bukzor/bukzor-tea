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

CUSTOMERS, ORDERS = "27ae8f78:data/customers.csv", "27ae8f78:data/orders.csv"
customers = source.records(CUSTOMERS)

current = {c["customer_id"]: c["region"] for c in sorted(customers, key=lambda c: c["valid_from"])}


def region(customer, day):
    return current[customer]


orders = [o for o in source.records(ORDERS, {"amount": money.dec}) if o["ordered_on"][:4] == "2026"]
totals = stats.sum_by(orders, lambda o: region(o["customer_id"], o["ordered_on"]), lambda o: o["amount"])
emit({"orders": len(orders), "by_region": dict(sorted(totals.items())), "west": totals["West"],
      "west_orders": sum(region(o["customer_id"], o["ordered_on"]) == "West" for o in orders)})
