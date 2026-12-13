#!/usr/bin/env python3
"""Derive result.json from the given file at its pinned commit."""
import csv, io, json, subprocess
raw = subprocess.check_output(["git", "show", "f072b66a:measure2/trials/clinic-outcomes.csv"], text=True)
rows = list(csv.DictReader(io.StringIO(raw)))
out = {"rows": len(rows), "methods": {}}
for m in sorted({r["method"] for r in rows}):
    rs = [r for r in rows if r["method"] == m]
    p = sum(int(r["patients"]) for r in rs)
    c = sum(int(r["recovered"]) for r in rs)
    rates = [int(r["recovered"]) / int(r["patients"]) for r in rs]
    out["methods"][m] = {"patients": p, "recovered": c, "rate": c / p,
                         "per_clinic_rates": rates,
                         "unweighted_mean_of_clinic_rates": sum(rates) / len(rates)}
out["higher"] = max(out["methods"], key=lambda m: out["methods"][m]["rate"])
json.dump(out, open("result.json", "w"), indent=2); print()
