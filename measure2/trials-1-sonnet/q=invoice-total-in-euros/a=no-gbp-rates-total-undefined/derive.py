"""Derive result.json from the two givens at their pinned commit.
Usage: derive.py [OUT]   (writes to stdout if OUT omitted)"""
import csv, io, json, subprocess, sys
from decimal import Decimal

COMMIT = "f072b66a"

def show(path):
    return subprocess.run(["git", "show", f"{COMMIT}:{path}"], check=True,
                          capture_output=True, text=True).stdout

invoices = list(csv.DictReader(io.StringIO(show("measure2/trials/invoices.csv"))))
rates = list(csv.DictReader(io.StringIO(show("measure2/trials/rates.csv"))))

rows, partial = [], Decimal("0")
for inv in invoices:
    cur, amt = inv["currency"], Decimal(inv["amount"])
    if cur == "EUR":
        rate, eur, n = None, amt, 0
        status = "eur-face-value"
    else:
        m = [r for r in rates if r["date"] == inv["date"] and r["currency"] == cur]
        n = len(m)
        if n == 1:
            rate = Decimal(m[0]["eur_per_unit"]); eur = amt * rate
            status = "rate-found"
        else:
            rate, eur, status = None, None, "no-rate" if n == 0 else "ambiguous"
    if eur is not None:
        partial += eur
    rows.append({"invoice": inv["invoice"], "date": inv["date"], "currency": cur,
                 "amount": inv["amount"], "matching_rate_rows": n, "status": status,
                 "rate": None if rate is None else str(rate),
                 "eur": None if eur is None else str(eur)})

out = {
    "givens_commit": COMMIT,
    "rates_currencies_present": sorted({r["currency"] for r in rates}),
    "rates_row_count": len(rates),
    "invoices": rows,
    "invoices_without_rate": [r["invoice"] for r in rows if r["status"] == "no-rate"],
    "twelve_invoice_total_eur": None,
    "partial_total_of_rated_invoices_eur": str(partial),
    "partial_invoice_count": sum(1 for r in rows if r["eur"] is not None),
}
s = json.dumps(out, indent=2) + "\n"
if len(sys.argv) > 1:
    open(sys.argv[1], "w").write(s)
else:
    sys.stdout.write(s)
