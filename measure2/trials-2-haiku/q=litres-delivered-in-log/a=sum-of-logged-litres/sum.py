#!/usr/bin/env -S python3 -I
"""Write result.json: each reading's id and litres from the given log, their count and total."""
import csv, io, json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
COMMIT, PATH = "f072b66a", "measure2/trials/meter-log.csv"
text = subprocess.run(["git", "-C", HERE, "show", f"{COMMIT}:{PATH}"],
                      capture_output=True, text=True, check=True).stdout
readings = [{"id": r["reading_id"], "litres": float(r["litres"])}
            for r in csv.DictReader(io.StringIO(text))]
result = {
    "given": {"commit": COMMIT, "path": PATH},
    "readings": readings,
    "count": len(readings),
    "total_litres": round(sum(r["litres"] for r in readings), 1),
}
with open(os.path.join(HERE, "result.json"), "w") as f:
    json.dump(result, f, indent=1)
    f.write("\n")
