#!/usr/bin/env -S python3 -I
"""Print result.json: the given payments in US dollars at each day's rate, by month and in all."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tally import money, source, stats, timeutil
from tally.out import emit

RATES, PAYMENTS = "b388e213:data/rates.csv", "b388e213:data/payments.csv"
rates = money.Rates((timeutil.day(r["day"]), money.dec(r["usd_per_eur"]))
                    for r in source.records(RATES))
payments = source.records(PAYMENTS, {"day": timeutil.day, "amount_eur": money.dec})
for p in payments:
    p["usd"] = money.cents(p["amount_eur"] * rates.on(p["day"]))
by_month = stats.sum_by(payments, lambda p: p["day"].strftime("%Y-%m"), lambda p: p["usd"])
emit({"payments": len(payments), "eur_total": sum(p["amount_eur"] for p in payments),
      "usd_by_month": dict(sorted(by_month.items())),
      "usd_total": sum(p["usd"] for p in payments)})
