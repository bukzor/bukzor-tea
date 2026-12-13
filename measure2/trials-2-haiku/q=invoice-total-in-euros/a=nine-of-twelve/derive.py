"""Derive result.json from the givens (read at their pinned commit)."""
import csv, io, json, subprocess
from decimal import Decimal

def given(path):
    out = subprocess.run(["git", "show", f"f072b66a:{path}"], check=True,
                         capture_output=True, text=True).stdout
    return list(csv.DictReader(io.StringIO(out)))

def derive():
    invs = given("measure2/trials/invoices.csv")
    rates = {(r["date"], r["currency"]): r["eur_per_unit"]
             for r in given("measure2/trials/rates.csv")}
    rows, unconverted = [], []
    for i in invs:
        cur = i["currency"]
        if cur == "EUR":
            rate = Decimal(1)
        elif (i["date"], cur) in rates:
            rate = Decimal(rates[(i["date"], cur)])
        else:
            unconverted.append({"invoice": i["invoice"], "date": i["date"],
                                "currency": cur, "amount": i["amount"],
                                "reason": "no rate row for this currency and date"})
            continue
        eur = Decimal(i["amount"]) * rate
        rows.append({"invoice": i["invoice"], "currency": cur, "amount": i["amount"],
                     "rate": str(rate), "eur": str(eur)})
    total = sum(Decimal(r["eur"]) for r in rows)
    eur_sub = sum(Decimal(r["eur"]) for r in rows if r["currency"] == "EUR")
    usd_sub = sum(Decimal(r["eur"]) for r in rows if r["currency"] == "USD")
    return {
        "converted": rows,
        "unconverted": unconverted,
        "eur_subtotal": str(eur_sub),
        "usd_subtotal_in_eur": str(usd_sub),
        "total_converted_unrounded": str(total),
        "total_converted_rounded_cent": str(total.quantize(Decimal("0.01"))),
        "currencies_in_rates": sorted({r[1] for r in rates}),
    }

if __name__ == "__main__":
    json.dump(derive(), open("result.json", "w"), indent=1)
    open("result.json", "a").write("\n")
