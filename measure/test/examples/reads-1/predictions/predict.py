"""Predictions for measure/held-out/reads-1: the reads count (no prices, tie
width W) and the cone of the 55 (seven prices, as EIGHT_PREDICTED)."""
import csv, json, sys
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
CERT = ROOT / "measure/formalization.certification.d"
sys.path.insert(0, str(CERT))
from snapshot_judged import counted
from tests.test_price_cone import COUNTS, FROM_SCORER, FROM_STRUCTURE, SEVEN, cone_of
from tests.test_eight_predicted import verdict
PACKET = ROOT / "measure/held-out/reads-1"
W = int(sys.argv[1])
def scorer(pair, side):
    rows = json.loads((PACKET / pair / side / "rows.json").read_text())
    return counted(rows)
out = {}
for blind in "XY":
    for row in csv.DictReader((PACKET / f"counts.{blind}.tsv").open(), delimiter="\t"):
        pair = row["pair"]
        d = int(row["reads_a"]) - int(row["reads_b"])
        reads = "tie" if abs(d) < W else ("b" if d > 0 else "a")
        out.setdefault(pair, {})[f"reads {blind}"] = f"{reads} ({row['reads_a']} vs {row['reads_b']})"
        found = {}
        for side in "ab":
            t = Counter()
            for col, feat in FROM_SCORER.items():
                t[feat] += scorer(pair, side).get(col, 0)
            for col, feat in FROM_STRUCTURE.items():
                t[feat] += int(row[f"{col}_{side}"])
            t["traced"] = int(row[f"untold_{side}"])
            found[side] = t
        margin = {f: found["a"][f] - found["b"][f] for f in sorted(SEVEN)}
        cone = set()
        for structure, count in COUNTS:
            counts, pairs = cone_of(structure, count)
            cone.add(verdict(counts, pairs, margin))
        out[pair][f"cone {blind}"] = " / ".join(sorted(cone))
for pair, v in sorted(out.items()):
    print(pair)
    for k, x in v.items():
        print("   ", k, ":", x)
