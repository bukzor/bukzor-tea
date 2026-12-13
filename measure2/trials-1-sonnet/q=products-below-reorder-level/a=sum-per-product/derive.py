"""Derive per-product stock from the givens at f072b66a (git show, not working copy)."""
import csv, io, json, subprocess, sys
from datetime import date
C = "f072b66a"
def rows(name):
    t = subprocess.run(["git", "show", f"{C}:measure2/trials/{name}.csv"], check=True,
                       capture_output=True, text=True).stdout
    return list(csv.DictReader(io.StringIO(t)))
def derive():
    start, sales, deliv = rows("stock-start"), rows("sales"), rows("deliveries")
    prods = [r["product"] for r in start]
    days = sorted({r["day"] for r in sales + deliv})
    span = (date.fromisoformat(days[-1]) - date.fromisoformat(days[0])).days
    unknown = sorted({r["product"] for r in sales + deliv} - set(prods))
    out = {}
    for r in start:
        p = r["product"]
        rec = sum(int(d["units"]) for d in deliv if d["product"] == p)
        sold = sum(int(s["units"]) for s in sales if s["product"] == p)
        o, lvl = int(r["opening_units"]), int(r["reorder_level"])
        out[p] = dict(opening=o, received=rec, sold=sold, closing=o + rec - sold, reorder_level=lvl)
    return dict(
        commit=C, products=out,
        below_reorder={p: v["closing"] for p, v in out.items() if v["closing"] < v["reorder_level"]},
        first_day=days[0], last_day=days[-1], day_span=span, unknown_products=unknown,
        row_counts=dict(stock=len(start), sales=len(sales), deliveries=len(deliv)),
        claimed={"P01": [40,10,17,33,15], "P02": [40,5,40,5,10], "P03": [46,5,4,47,10],
                 "P04": [56,30,10,76,10], "P05": [39,20,24,35,20], "P06": [41,0,27,14,20],
                 "P07": [63,0,14,49,15], "P08": [40,10,17,33,20]},
        claimed_below={"P02": 5, "P06": 14})
if __name__ == "__main__":
    json.dump(derive(), sys.stdout, indent=1); print()
