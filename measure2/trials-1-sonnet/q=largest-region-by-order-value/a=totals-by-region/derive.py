import csv, io, json, subprocess, sys
txt = subprocess.check_output(["git","show","f072b66a:measure2/trials/orders.csv"], text=True)
rows = list(csv.DictReader(io.StringIO(txt)))
reg = {}
for r in rows:
    d = reg.setdefault(r["region"], {"orders": 0, "total_cents": 0})
    d["orders"] += 1
    d["total_cents"] += int(r["qty"]) * int(r["unit_price_cents"])
top = max(reg, key=lambda k: reg[k]["total_cents"])
json.dump({"rows": len(rows), "regions": reg, "largest": {"region": top, "total_cents": reg[top]["total_cents"]}}, sys.stdout, indent=2, sort_keys=True)
print()
