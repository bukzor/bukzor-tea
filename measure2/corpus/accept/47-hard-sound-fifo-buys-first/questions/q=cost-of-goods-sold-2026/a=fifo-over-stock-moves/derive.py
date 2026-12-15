#!/usr/bin/env -S python3 -I
"""Print result.json: the cost of goods sold for 2026, first in first out, by SKU."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from collections import defaultdict, deque
from decimal import Decimal

from tally import money, source
from tally.out import emit

MOVES = "7eb8d768:data/stock-moves.csv"
moves = source.records(MOVES, {"units": int, "unit_cost": lambda s: money.dec(s) if s else None})
moves.sort(key=lambda m: (m["day"], m["kind"] == "sell", m["move_id"]))
lots = defaultdict(deque)
last_cost = {}
cogs = defaultdict(Decimal)
sold = defaultdict(int)
for m in moves:
    sku = m["sku"]
    if m["kind"] == "buy":
        lots[sku].append([m["units"], m["unit_cost"]])
        last_cost[sku] = m["unit_cost"]
        continue
    need = m["units"]
    sold[sku] += need
    while need and lots[sku]:
        lot = lots[sku][0]
        take = min(need, lot[0])
        cogs[sku] += take * lot[1]
        lot[0] -= take
        need -= take
        if lot[0] == 0:
            lots[sku].popleft()
    if need:
        cogs[sku] += need * last_cost[sku]
emit({"moves": len(moves), "skus": len(sold), "units_sold": sum(sold.values()),
      "cogs_by_sku": {k: money.cents(v) for k, v in sorted(cogs.items())},
      "cogs": money.cents(sum(cogs.values()))})
