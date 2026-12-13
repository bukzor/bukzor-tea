# /// script
# requires-python = ">=3.13"
# dependencies = ["pytest"]
# ///
"""The pilot: every pair, change and side in `changes/`, repeated, in a shuffled order.

    uv run measure/harness/pilot.py PILOT REPS WORKERS [PAIR ...]

With PAIRs named, only their changes run.

Appends a record per run to `runs/<PILOT>.jsonl`, and on a rerun does only the
runs still missing. Stops when the first runs show the isolation failing, or
when a run passes `TOKEN_LIMIT`.
"""

import json
import random
import sys
from collections import Counter
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from harness import CHANGES, HERE, MEASURE, PAIR_DIRS, run_one

TOKEN_LIMIT = 300_000
FIRST_CHECKED = 4
Cell = tuple[str, str, str]


def cells(pairs: Sequence[str]) -> list[Cell]:
    """(pair, side, change) for each change's acceptance tests on disk, of the
    named pairs, or of all when none is named; a pair is a path from `measure/`."""
    found = []
    for accept in sorted(CHANGES.glob("*/*/accept/*")):
        side, change, pair = (
            accept.name,
            accept.parent.parent.name,
            accept.parent.parent.parent.name,
        )
        if pairs and pair not in pairs:
            continue
        (found_pair,) = [
            p
            for d in PAIR_DIRS
            for p in MEASURE.glob(f"{d.relative_to(MEASURE)}/{pair}")
        ]
        found.append((str(found_pair.relative_to(MEASURE)), side, change))
    return found


def schedule(
    all_cells: Sequence[Cell], reps: int, done: Counter[Cell], seed: int
) -> list[tuple[Cell, int]]:
    jobs = [(c, rep) for c in all_cells for rep in range(done[c], reps)]
    random.Random(seed).shuffle(jobs)
    return jobs


def stop_reason(record: dict[str, object], checked: bool) -> str | None:
    isolation = record["isolation"]
    assert isinstance(isolation, dict), record
    if checked and isolation["problems"]:
        return f"isolation failed in run {record['run_id']}: {isolation['problems']}"
    tokens = record["tokens_total"]
    assert isinstance(tokens, int), record
    if tokens > TOKEN_LIMIT:
        return f"run {record['run_id']} read and wrote {tokens} tokens"
    return None


def run_jobs(
    pool: ThreadPoolExecutor,
    pilot: str,
    jobs: Sequence[tuple[Cell, int]],
    out: Path,
    checked: bool,
) -> str | None:
    """Run the jobs, appending each record as it lands; why it stopped early, if it did."""
    futures = [
        pool.submit(run_one, pilot, pair, side, change, rep)
        for (pair, side, change), rep in jobs
    ]
    reason = None
    for future in as_completed(futures):
        if future.cancelled():
            continue
        record = future.result()
        with out.open("a") as f:
            f.write(json.dumps(record) + "\n")
        print(
            json.dumps(
                {
                    k: record[k]
                    for k in (
                        "run_id",
                        "pair",
                        "side",
                        "change",
                        "tokens_total",
                        "accept",
                    )
                }
            ),
            file=sys.stderr,
        )
        reason = reason or stop_reason(record, checked)
        if reason:
            for other in futures:
                other.cancel()
    return reason


def main(argv: Sequence[str]) -> None:
    pilot, reps, workers, pairs = argv[0], int(argv[1]), int(argv[2]), argv[3:]
    out = HERE / "runs" / f"{pilot}.jsonl"
    out.parent.mkdir(exist_ok=True)
    records = (
        [json.loads(line) for line in out.read_text().splitlines()]
        if out.exists()
        else []
    )
    done = Counter((r["pair"], r["side"], r["change"]) for r in records)
    jobs = schedule(cells(pairs), reps, done, seed=len(records))
    n_first = max(0, FIRST_CHECKED - len(records))
    print(
        f"{len(jobs)} runs to do, the first {n_first} checked for isolation",
        file=sys.stderr,
    )
    with ThreadPoolExecutor(workers) as pool:
        reason = run_jobs(pool, pilot, jobs[:n_first], out, checked=True)
        reason = reason or run_jobs(pool, pilot, jobs[n_first:], out, checked=False)
    if reason:
        sys.exit(f"stopped: {reason}")


if __name__ == "__main__":
    main(sys.argv[1:])
