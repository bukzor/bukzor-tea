#!/usr/bin/env -S python3 -I
"""Print result.json: each expense in USD, by the given rates, and their total."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


EXPENSES, RATES = "2664f55c:data/expenses.csv", "2664f55c:data/rates.csv"
rate = {r["currency"].upper(): float(r["usd_per_unit"])
        for r in csv.DictReader(io.StringIO(show(RATES)))}
usd = {r["expense_id"]: round(float(r["amount"]) * rate[r["currency"].upper()], 2)
       for r in csv.DictReader(io.StringIO(show(EXPENSES)))}
print(json.dumps({"usd": usd, "total_usd": round(sum(usd.values()), 2)}, indent=1))
