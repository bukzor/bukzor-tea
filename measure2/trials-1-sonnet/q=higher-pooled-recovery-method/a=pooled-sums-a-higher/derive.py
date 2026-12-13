"""Derive result.json from the given file at its pinned commit."""
import csv, io, json, subprocess
COMMIT, PATH = "f072b66a", "measure2/trials/clinic-outcomes.csv"
text = subprocess.run(["git", "show", f"{COMMIT}:{PATH}"], check=True,
                      capture_output=True, text=True).stdout
rows = list(csv.DictReader(io.StringIO(text)))
tot = {}
for r in rows:
    t = tot.setdefault(r["method"], {"patients": 0, "recovered": 0})
    t["patients"] += int(r["patients"]); t["recovered"] += int(r["recovered"])
for t in tot.values():
    t["rate"] = round(t["recovered"] / t["patients"], 4)
out = {"data_rows": len(rows), "clinics": len({r["clinic"] for r in rows}),
       "methods": tot, "higher": max(tot, key=lambda m: tot[m]["rate"]),
       "rate_difference": round(tot["A"]["rate"] - tot["B"]["rate"], 4)}
print(json.dumps(out, indent=2))
