#!/usr/bin/env -S python3 -I
"""Print result.json: each account's lowest balance over 2026, and any below zero."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import money, source
from tally.out import emit

ACCOUNTS, POSTINGS = "9f12508f:data/accounts.csv", "9f12508f:data/transactions.csv"
balance = {a["account_id"]: a["opening"] for a in source.records(ACCOUNTS, {"opening": money.dec})}
lowest = dict(balance)
postings = source.records(POSTINGS, {"amount": money.dec})
for p in sorted(postings, key=lambda p: (p["posted_on"], p["txn_id"])):
    balance[p["account_id"]] += p["amount"]
    lowest[p["account_id"]] = min(lowest[p["account_id"]], balance[p["account_id"]])
emit({"accounts": len(balance), "postings": len(postings),
      "lowest": min(lowest.values()),
      "below_zero": sorted(a for a, v in lowest.items() if v < 0),
      "closing_total": sum(balance.values())})
