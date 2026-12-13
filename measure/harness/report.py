# /// script
# requires-python = ">=3.13"
# ///
"""The pilot's numbers, as Markdown tables: per cell, per pair-and-change, and the noise.

    uv run measure/harness/report.py PILOT

Two token measures per run:

- `total`: input, cache writes, cache reads and output, summed over every
  request. What the run costs; each turn re-reads the whole context, so it
  scales with turns times context.
- `context`: the last request's input and output, less the first request's
  input. What the changer read and wrote for the task, each token once,
  without the fixed prompt and tools.
"""

import json
import statistics
import sys
from collections import defaultdict
from collections.abc import Mapping, Sequence
from pathlib import Path

HERE = Path(__file__).resolve().parent
Z = 1.96 + 0.84  # two-sided 5%, power 80%


def num(record: Mapping[str, object], *keys: str) -> float:
    """The number at `record[k1][k2]...`."""
    value: object = record
    for key in keys:
        assert isinstance(value, Mapping), (keys, value)
        value = value[key]
    assert isinstance(value, (int, float)), (keys, value)
    return value


def context_tokens(record: Mapping[str, object]) -> int:
    sizes = record["requests"]
    assert isinstance(sizes, list) and sizes, record
    (first_in, _), (last_in, last_out) = sizes[0], sizes[-1]
    return last_in - first_in + last_out


def spread(xs: Sequence[float]) -> dict[str, float]:
    med = statistics.median(xs)
    return {
        "median": med,
        "min": min(xs),
        "max": max(xs),
        "range": max(xs) - min(xs),
        "sd": statistics.stdev(xs),
    }


def separated(xs: Sequence[float], ys: Sequence[float]) -> bool:
    """Every run of one side below every run of the other (Mann-Whitney U = 0)."""
    return max(xs) < min(ys) or max(ys) < min(xs)


def by_cell(
    records: Sequence[Mapping[str, object]],
) -> dict[tuple[str, str, str], list[Mapping[str, object]]]:
    cells: dict[tuple[str, str, str], list[Mapping[str, object]]] = defaultdict(list)
    for r in records:
        cells[str(r["pair"]).split("/")[-1], str(r["change"]), str(r["side"])].append(r)
    return dict(sorted(cells.items()))


def cell_table(cells: Mapping[tuple[str, str, str], list[Mapping[str, object]]]) -> str:
    rows = [
        "| pair | change | side | n | ok | total: median (min-max) | context: median (min-max) | output | turns | pkg +/- |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for (pair, change, side), rs in cells.items():
        t = spread([num(r, "tokens_total") for r in rs])
        c = spread([context_tokens(r) for r in rs])
        ok = sum(1 for r in rs if num(r, "accept", "passed"))
        out = statistics.median(num(r, "usage", "output") for r in rs)
        turns = statistics.median(num(r, "num_turns") for r in rs)
        pkg = statistics.median(
            num(r, "diff", "pkg_added") + num(r, "diff", "pkg_removed") for r in rs
        )
        rows.append(
            f"| {pair[:24]} | {change} | {side} | {len(rs)} | {ok}/{len(rs)} | "
            f"{t['median']:,.0f} ({t['min']:,.0f}-{t['max']:,.0f}) | "
            f"{c['median']:,.0f} ({c['min']:,.0f}-{c['max']:,.0f}) | {out:,.0f} | {turns:g} | {pkg:g} |"
        )
    return "\n".join(rows)


def comparison_table(
    cells: Mapping[tuple[str, str, str], list[Mapping[str, object]]],
) -> str:
    rows = [
        "| pair | change | measure | median a | median b | b - a | pooled sd | separated | runs/side for this b - a |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    pairs = sorted({(p, ch) for p, ch, _ in cells})
    for pair, change in pairs:
        for name, get in (
            ("total", lambda r: num(r, "tokens_total")),
            ("context", context_tokens),
        ):
            a = [get(r) for r in cells[pair, change, "a"]]
            b = [get(r) for r in cells[pair, change, "b"]]
            sa, sb = spread(a), spread(b)
            diff = sb["median"] - sa["median"]
            sd = ((sa["sd"] ** 2 + sb["sd"] ** 2) / 2) ** 0.5
            need = 2 * (Z * sd / diff) ** 2 if diff else float("inf")
            rows.append(
                f"| {pair[:24]} | {change} | {name} | {sa['median']:,.0f} | {sb['median']:,.0f} | "
                f"{diff:+,.0f} | {sd:,.0f} | {'yes' if separated(a, b) else 'no'} | {need:,.1f} |"
            )
    return "\n".join(rows)


def noise_table(
    cells: Mapping[tuple[str, str, str], list[Mapping[str, object]]],
) -> str:
    rows = [
        "| measure | median of cell medians | median within-cell range | median within-cell sd | sd / median |",
        "| --- | --- | --- | --- | --- |",
    ]
    for name, get in (
        ("total", lambda r: num(r, "tokens_total")),
        ("context", context_tokens),
        ("output", lambda r: num(r, "usage", "output")),
    ):
        ss = [spread([get(r) for r in rs]) for rs in cells.values()]
        med = statistics.median(s["median"] for s in ss)
        rng = statistics.median(s["range"] for s in ss)
        sd = statistics.median(s["sd"] for s in ss)
        rows.append(
            f"| {name} | {med:,.0f} | {rng:,.0f} | {sd:,.0f} | {sd / med:.0%} |"
        )
    return "\n".join(rows)


def main(argv: Sequence[str]) -> None:
    (pilot,) = argv
    records = [
        json.loads(line)
        for line in (HERE / "runs" / f"{pilot}.jsonl").read_text().splitlines()
    ]
    cells = by_cell(records)
    leaks = [r["run_id"] for r in records if r["isolation"]["problems"]]
    cost = sum(r["cost_usd"] or 0 for r in records)
    print(
        f"{len(records)} runs, ${cost:.2f}, isolation problems in {leaks or 'none'}\n"
    )
    print(cell_table(cells), "\n")
    print(comparison_table(cells), "\n")
    print(noise_table(cells))


if __name__ == "__main__":
    main(sys.argv[1:])
