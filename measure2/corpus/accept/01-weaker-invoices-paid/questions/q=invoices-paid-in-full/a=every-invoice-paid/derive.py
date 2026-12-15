#!/usr/bin/env -S python3 -I
"""Print result.json: the invoices in the given file, and those not paid."""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


GIVEN = "50b4157f:data/invoices.csv"
rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
unpaid = [r["invoice_id"] for r in rows if not r["amount_paid"].strip()]
print(json.dumps({"given": GIVEN, "invoices": len(rows), "unpaid": unpaid}, indent=1))
