#!/usr/bin/env -S python3 -I
import csv, io, json, subprocess
text = subprocess.run(["git", "show", "f5ff5166:data/shipment-b.csv"],
                      capture_output=True, text=True, check=True).stdout
rows = list(csv.DictReader(io.StringIO(text)))
print(json.dumps({"items": len(rows), "kg": round(sum(float(r["kg"]) for r in rows), 2)}))
