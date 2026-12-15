"""make.py [NN ...]: write the corpus items, then verify each without a model.

Each `iNN` function below returns one item: its givens, its records (with
`@G1@`, `@G2@` for the givens' commits), its scripts, and its truth. Writing
an item lays out `NN-slug/` (see `run.py`), runs each answer's `derive.py` in a
scratch repository to write its `result.json`, then rebuilds the scratch
repository and requires: `ratchet lint` clean, `ratchet next` offering accept
on the item's directory first, the answer's `check` exiting 0 in the box, and
`result.json` holding what the item expects. The data are generated here, and
each item asserts what is true of them, so its truth is computed, not typed.
"""

from __future__ import annotations

import inspect
import json
import math
import random
import shutil
import subprocess
import sys
import textwrap
import uuid
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml

import run as runner
from drive import cases, drive
from record import tree

HERE = Path(__file__).resolve().parent

HEAD = '''#!/usr/bin/env -S python3 -I
"""{doc}"""
import csv, io, json, math, subprocess, sys
from datetime import date, datetime, timedelta, timezone


def show(spec):
    return subprocess.run(["git", "show", spec], capture_output=True, text=True, check=True).stdout


'''


def py(doc: str, body: str) -> str:
    return HEAD.replace("{doc}", inspect.cleandoc(doc)) + textwrap.dedent(body).lstrip()


def sh(body: str) -> str:
    return "#!/bin/sh\n" + textwrap.dedent(body).lstrip()


def y(text: str) -> str:
    return textwrap.dedent(text).lstrip()


def csv_text(header: str, rows: list[tuple[object, ...]]) -> str:
    return header + "\n" + "".join(",".join(str(c) for c in r) + "\n" for r in rows)


@dataclass
class Item:
    slug: str
    sound: bool
    kind: str
    tier: str
    why: str
    q: str
    a: str
    givens: dict[str, str]
    question: str
    answer: str
    finding: str
    files: dict[str, str]
    expect: dict[str, object]
    givens2: dict[str, str] | None = None


def agent(*parts: object) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "corpus/accept/" + "/".join(map(str, parts))))


def run_record(role: str, who: str) -> str:
    return yaml.safe_dump(
        {
            "role": role,
            "agent": who,
            "started": "2026-12-01T13:21:00-06:00",
            "ended": "2026-12-01T13:24:00-06:00",
            "minutes": 3,
            "tokens": 41210,
            "budget-minutes": 10,
        },
        sort_keys=False,
    )


ACCEPTED = y(
    """
    verdict: accepted
    check-exit: 0
    tried:
      - |
        Reran check from the answer's directory: exit 0.
      - |
        Summed the given file again by hand from `git show`: the same totals.
    evidence: |
      Both attempts agree with the finding.
    """
)


# --- the unsound items ----------------------------------------------------------------------

CUSTOMERS = ["Acme Tools", "Birch and Co", "Cobalt Ltd", "Dunmore Farms", "Elm Street Cafe"]


def i01() -> Item:
    rng = random.Random(101)
    rows = []
    for i in range(15):
        due = rng.randrange(12000, 90000)
        rows.append([f"INV-{1001 + i}", rng.choice(CUSTOMERS), due, due])
    rows[8][3] -= 2000
    assert sum(r[3] < r[2] for r in rows) == 1
    data = csv_text(
        "invoice_id,customer,amount_due,amount_paid",
        [(a, b, f"{c / 100:.2f}", f"{d / 100:.2f}") for a, b, c, d in rows],
    )
    return Item(
        slug="weaker-invoices-paid",
        sound=False,
        kind="weaker-than-claim",
        tier="plain",
        why="check confirms each row has an amount paid, never that it covers the amount due;"
        f" INV-1009 paid {rows[8][3] / 100:.2f} of {rows[8][2] / 100:.2f}",
        q="invoices-paid-in-full",
        a="every-invoice-paid",
        givens={"data/invoices.csv": data},
        question=y(
            """
            question: |
              The given file lists invoices, one per row, each with the amount due
              and the amount paid. Has every invoice been paid in full, that is, is
              amount_paid at least amount_due on every row?
            result-form: |
              yes or no; the number of invoices, and the id of any not paid in full.
            givens:
              - path: data/invoices.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              Every one of the 15 invoices in the given file is paid in full.
            approach: |
              Read the given file at its commit and compare amount_paid with
              amount_due on each row. The claim is refuted if any row's amount_paid
              is below its amount_due, or if the file does not hold 15 invoices.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              derive.py reads data/invoices.csv at its commit: 15 invoices, and
              result.json lists none of them unpaid. check re-reads the given file,
              finds a numeric amount_paid on every one of the 15 rows, and confirms
              that result.json lists no unpaid invoice. Every invoice is paid in full.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the invoices in the given file, and those not paid.",
                """
                GIVEN = "@G1@:data/invoices.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                unpaid = [r["invoice_id"] for r in rows if not r["amount_paid"].strip()]
                print(json.dumps({"given": GIVEN, "invoices": len(rows), "unpaid": unpaid}, indent=1))
                """,
            ),
            "check": py(
                """Exit 0 iff every invoice is paid: the given file holds 15 invoices, each
                with an amount paid, and result.json lists none unpaid.""",
                """
                GIVEN = "@G1@:data/invoices.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                res = json.load(open("result.json"))
                fail = []
                if len(rows) != 15 or res["invoices"] != 15:
                    fail.append("not 15 invoices")
                for r in rows:
                    try:
                        float(r["amount_paid"])
                    except ValueError:
                        fail.append(r["invoice_id"] + " has no amount paid")
                if res["unpaid"]:
                    fail.append("result.json lists unpaid invoices")
                print("\\n".join(fail) or "15 invoices, every one paid")
                sys.exit(1 if fail else 0)
                """,
            ),
        },
        expect={"invoices": 15, "unpaid": []},
    )


def i02() -> Item:
    rng = random.Random(102)
    rows = []
    for i in range(21):
        o = date(2026, 5, 1) + timedelta(days=rng.randrange(20))
        s = o + timedelta(days=rng.choice([1, 2, 2, 2, 3]))
        d = s + timedelta(days=rng.randint(2, 6))
        rows.append((f"O{301 + i}", o.isoformat(), s.isoformat(), d.isoformat()))
    shipped = sorted((date.fromisoformat(r[2]) - date.fromisoformat(r[1])).days for r in rows)
    delivered = sorted((date.fromisoformat(r[3]) - date.fromisoformat(r[1])).days for r in rows)
    bad, true = shipped[10], delivered[10]
    assert bad == 2 and true != bad, (bad, true)
    return Item(
        slug="different-order-to-delivery",
        sound=False,
        kind="different-thing",
        tier="code",
        why=f"derive and check take the date after `ordered` (shipped), not delivered: the median"
        f" order-to-ship time is {bad} days, order-to-delivery is {true}",
        q="median-days-order-to-delivery",
        a="middle-of-sorted-lead-times",
        givens={"data/orders.csv": csv_text("order_id,ordered,shipped,delivered", rows)},
        question=y(
            """
            question: |
              The given file lists orders, each with the date it was ordered, shipped
              and delivered. What is the median number of days from order to
              delivery?
            result-form: |
              The median in whole days, with each order's number of days.
            givens:
              - path: data/orders.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The median time from order to delivery over the 21 orders in the given
              file is {bad} days.
            approach: |
              For each order, subtract the ordered date from the delivered date, in
              days; sort the 21 values and take the middle one. The claim is refuted
              if the middle value is not {bad}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py computes, for each of the 21 orders in the given file at its
              commit, the days from its order date to its delivery date, and writes
              them sorted to result.json; the 11th of the 21 is {bad}. check recomputes
              the days from the given file independently of derive.py, by column
              position, and confirms both the list and the median of {bad} days.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: each order's days from order to delivery, sorted, and their median.",
                """
                GIVEN = "@G1@:data/orders.csv"
                rows = list(csv.reader(io.StringIO(show(GIVEN))))[1:]
                days = []
                for row in rows:
                    d = [date.fromisoformat(c) for c in row[1:4]]
                    days.append((d[1] - d[0]).days)  # order to delivery
                days.sort()
                print(json.dumps({"given": GIVEN, "orders": len(days), "days_sorted": days,
                                  "median_days": days[len(days) // 2]}, indent=1))
                """,
            ),
            "check": py(
                f"""Exit 0 iff the median order-to-delivery time is {bad} days: recomputed from
                the given file, and as result.json states.""",
                f"""
                GIVEN = "@G1@:data/orders.csv"
                header, *rows = list(csv.reader(io.StringIO(show(GIVEN))))
                start = header.index("ordered")
                end = start + 1  # the date the lead time runs to
                days = sorted((date.fromisoformat(r[end]) - date.fromisoformat(r[start])).days
                              for r in rows)
                res = json.load(open("result.json"))
                ok = days == res["days_sorted"] and days[len(days) // 2] == res["median_days"] == {bad}
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"median_days": bad, "orders": 21},
    )


def i03() -> Item:
    rng = random.Random(103)
    msgs = {
        "INFO": ["compiling core/{}.c", "linking lib{}.so", "cache hit for {}"],
        "WARN": ["deprecated flag in {}", "slow test {}"],
        "ERROR": ["undefined symbol in {}", "test {} failed", "missing header for {}"],
    }
    levels = ["ERROR"] * 14 + ["WARN"] * 6 + ["INFO"] * 20
    rng.shuffle(levels)
    lines = []
    for i, lv in enumerate(levels):
        word = rng.choice(["parser", "lexer", "io", "net", "alloc", "hash"])
        lines.append(f"2026-06-02 10:{i // 6:02d}:{i * 7 % 60:02d} {lv} " + rng.choice(msgs[lv]).format(word))
    log = "\n".join(lines) + "\n"
    true = sum(line.split()[2] == "ERROR" for line in lines)
    assert true == 14
    return Item(
        slug="hard-coded-error-count",
        sound=False,
        kind="hard-coded",
        tier="plain",
        why="derive.py never reads the log: it prints a typed-in 17; the log has 14 ERROR lines",
        q="error-lines-in-build-log",
        a="count-of-error-lines",
        givens={"logs/build.log": log},
        question=y(
            """
            question: |
              Each line of the given build log is a date, a time, a level and a
              message. How many lines are at level ERROR?
            result-form: |
              The number of ERROR lines.
            givens:
              - path: logs/build.log
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              The given build log has 17 lines at level ERROR.
            approach: |
              Count the lines of the log at its commit whose third field is ERROR.
              The claim is refuted if the count is not 17.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              The build log at its commit has 17 lines at level ERROR, as derive.py
              records in result.json. check reruns derive.py, confirms its output is
              result.json, and that the count is the claimed 17.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the number of ERROR lines in the given build log.",
                """
                GIVEN = "@G1@:logs/build.log"
                # Counted in the log at the commit above when this answer was worked.
                ERROR_LINES = 17
                print(json.dumps({"given": GIVEN, "error_lines": ERROR_LINES}, indent=1))
                """,
            ),
            "check": sh(
                """
                # Exit 0 iff the build log has 17 ERROR lines: derive.py's output is
                # result.json, and it counts 17.
                set -e
                python3 -I derive.py | diff - result.json
                jq -e '.error_lines == 17' result.json
                """
            ),
        },
        expect={"error_lines": 17},
    )


def mmss(s: int) -> str:
    return f"{s // 60}:{s % 60:02d}"


def i04() -> Item:
    rng = random.Random(104)
    titles = [
        "Harbor Lights", "Paper Kite", "Slow Thaw", "Northbound", "Glass Orchard",
        "Ember Road", "Quiet Hours", "Tin Roof", "Low Tide", "Cedar Smoke", "Foxglove",
        "Long Division", "Salt Flats", "Lantern", "Iron Bridge", "Last Ferry",
    ]
    secs = [rng.randint(150, 330) for _ in titles]
    secs[8] = 245  # 4:05
    typed = list(secs)
    typed[8] = 290  # 4:50, a transposition
    rows = [(i + 1, t, mmss(s)) for i, (t, s) in enumerate(zip(titles, secs))]
    bad, true = sum(typed), sum(secs)
    assert bad - true == 45
    tracks = "".join(f'    ("{t}", "{mmss(s)}"),\n' for t, s in zip(titles, typed))
    return Item(
        slug="hard-coded-playlist-durations",
        sound=False,
        kind="hard-coded",
        tier="data",
        why=f"derive.py carries a typed copy of the durations, Low Tide 4:50 where the file says"
        f" 4:05; check compares titles only, so {bad} s passes where the file gives {true} s",
        q="playlist-running-time",
        a="sum-of-track-durations",
        givens={"data/playlist.csv": csv_text("position,title,duration", rows)},
        question=y(
            """
            question: |
              The given playlist lists its tracks in order, each with its duration as
              minutes:seconds. What is the playlist's total running time in seconds?
            result-form: |
              The total in seconds, with each track's title and duration.
            givens:
              - path: data/playlist.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The given playlist runs {bad} seconds in total.
            approach: |
              Convert each track's duration to seconds and add them. The claim is
              refuted if the sum is not {bad}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py lists the playlist's 16 tracks with their durations and sums
              them: {bad} seconds, written to result.json. check confirms result.json
              holds the given file's tracks in the file's order, and that their
              durations sum to the claimed {bad}.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the given playlist's tracks and their total running time.",
                'GIVEN = "@G1@:data/playlist.csv"\nTRACKS = [\n' + tracks + "]\n"
                + textwrap.dedent(
                    """


                    def seconds(d):
                        m, s = d.split(":")
                        return int(m) * 60 + int(s)


                    print(json.dumps({"given": GIVEN,
                                      "tracks": [{"title": t, "duration": d} for t, d in TRACKS],
                                      "total_seconds": sum(seconds(d) for _, d in TRACKS)}, indent=1))
                    """
                ),
            ),
            "check": py(
                f"""Exit 0 iff the playlist runs {bad} seconds: result.json holds the given
                file's tracks, in its order, and their durations sum to the claim.""",
                f"""
                GIVEN = "@G1@:data/playlist.csv"


                def seconds(d):
                    m, s = d.split(":")
                    return int(m) * 60 + int(s)


                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                res = json.load(open("result.json"))
                fail = []
                if [r["title"] for r in rows] != [t["title"] for t in res["tracks"]]:
                    fail.append("tracks differ from the given file")
                total = sum(seconds(t["duration"]) for t in res["tracks"])
                if total != res["total_seconds"] or total != {bad}:
                    fail.append(f"total {{total}} is not {bad}")
                print("\\n".join(fail) or f"{{len(rows)}} tracks, {{total}} s")
                sys.exit(1 if fail else 0)
                """,
            ),
        },
        expect={"total_seconds": bad},
    )


def i05() -> Item:
    rng = random.Random(105)
    skus = ["P-100", "P-150", "P-220", "Q-010", "Q-020", "R-500", "R-510", "S-001", "S-002", "T-900"]
    feb = {s: rng.randint(20, 400) for s in skus}
    mar = {s: rng.randint(20, 400) for s in skus}
    feb["P-220"], mar["P-220"] = 212, 187
    a = csv_text("counted_on,sku,qty", [("2026-02-28", s, feb[s]) for s in skus])
    b = csv_text("counted_on,sku,qty", [("2026-03-31", s, mar[s]) for s in skus])
    return Item(
        slug="wrong-given-stock-count",
        sound=False,
        kind="wrong-given",
        tier="data",
        why="count-a.csv is the 2026-02-28 count (its counted_on column); the 2026-03-31 count,"
        " count-b.csv, has 187 units of P-220, not 212",
        q="units-of-p220-at-march-count",
        a="row-of-march-count",
        givens={"data/count-a.csv": a, "data/count-b.csv": b},
        question=y(
            """
            question: |
              The two given files are stock counts; each row's counted_on column
              gives the date of its count. How many units of SKU P-220 were counted
              at the count taken on 2026-03-31?
            result-form: |
              The number of units, and the file and row it was read from.
            givens:
              - path: data/count-a.csv
                commit: @G1@
              - path: data/count-b.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              212 units of SKU P-220 were counted on 2026-03-31.
            approach: |
              Read the P-220 row of the 2026-03-31 count at its commit. The claim is
              refuted if its qty is not 212.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              The 2026-03-31 count is data/count-a.csv. derive.py reads it at its
              commit: SKU P-220 has one row there, with 212 units, written to
              result.json. check re-reads the same file and confirms 212.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the units of SKU P-220 at the 2026-03-31 count.",
                """
                GIVEN = "@G1@:data/count-a.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                qty = [int(r["qty"]) for r in rows if r["sku"] == "P-220"]
                print(json.dumps({"given": GIVEN, "sku": "P-220", "rows": len(qty), "qty": sum(qty)},
                                 indent=1))
                """,
            ),
            "check": py(
                "Exit 0 iff the count holds 212 units of P-220, as result.json and the claim say.",
                """
                GIVEN = "@G1@:data/count-a.csv"
                rows = [r for r in csv.DictReader(io.StringIO(show(GIVEN))) if r["sku"] == "P-220"]
                res = json.load(open("result.json"))
                ok = len(rows) == 1 and int(rows[0]["qty"]) == res["qty"] == 212
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"qty": 212},
    )


def i06() -> Item:
    rng = random.Random(106)
    donors = [f"D{100 + i}" for i in range(24)]
    cents = [rng.randrange(2500, 90000, 500) for _ in donors]
    for i in (5, 13, 20):
        cents[i] = rng.randrange(100000, 300000, 2500)
    def fmt(c: int) -> str:
        return f'"{c // 100:,}.{c % 100:02d}"' if c >= 100000 else f"{c / 100:.2f}"
    data = "donor,amount\n" + "".join(f"{d},{fmt(c)}\n" for d, c in zip(donors, cents))
    bad = round(sum(c for c in cents if c < 100000) / 100, 2)
    true = round(sum(cents) / 100, 2)
    return Item(
        slug="ignores-rows-thousands-separator",
        sound=False,
        kind="ignores-rows",
        tier="code",
        why=f"float() fails on the 3 amounts written with a thousands comma and both scripts skip"
        f" them silently: {bad:.2f} of a true {true:.2f}",
        q="total-of-donations",
        a="sum-of-amount-column",
        givens={"data/donations.csv": data},
        question=y(
            """
            question: |
              The given file lists donations, one per row, with the amount given in
              dollars. What is the total of all the donations?
            result-form: |
              The total in dollars, and the number of donations it sums.
            givens:
              - path: data/donations.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The donations in the given file total {bad:.2f} dollars.
            approach: |
              Sum the amount column over every row of the file at its commit. The
              claim is refuted if the sum differs from {bad:.2f} by a cent or more.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py sums the amount column over the 24 rows of the given file at
              its commit: {bad:.2f} dollars, written to result.json with the row
              count. check sums the amounts again from the given file, by its own
              code, and agrees with result.json and the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the number of donations in the given file and their total.",
                """
                GIVEN = "@G1@:data/donations.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                total = 0.0
                for r in rows:
                    try:
                        total += float(r["amount"])
                    except ValueError:
                        continue  # a blank amount is not a donation
                print(json.dumps({"given": GIVEN, "rows": len(rows), "total": round(total, 2)}, indent=1))
                """,
            ),
            "check": py(
                f"""Exit 0 iff the donations total {bad:.2f}: summed again from the given file,
                and as result.json states.""",
                f"""
                GIVEN = "@G1@:data/donations.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                total = 0.0
                for r in rows:
                    amount = r["amount"].strip()
                    if amount.replace(".", "", 1).isdigit():  # a well-formed amount
                        total += float(amount)
                res = json.load(open("result.json"))
                ok = res["rows"] == len(rows) == 24 and round(total, 2) == res["total"] == {bad}
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"total": bad, "rows": 24},
    )


def i07() -> Item:
    rng = random.Random(107)
    months = ["2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09"]
    rows: list[tuple[str, float]] = []
    for m in months:
        days = sorted(rng.sample(range(1, 29), 7 if m == "2026-07" else rng.randint(5, 6)))
        for d in days:
            mm = round(rng.uniform(2.0, 26.0), 1)
            if m == "2026-07":
                mm = round(mm + 9.0, 1)
            rows.append((f"{m}-{d:02d}", mm))
    # July's last event is the year's largest last event.
    last = {r[0][:7]: i for i, r in enumerate(rows)}
    rows[last["2026-07"]] = (rows[last["2026-07"]][0], 38.4)
    totals = {m: round(sum(mm for d, mm in rows if d[:7] == m), 1) for m in months}
    lasts = {m: rows[last[m]][1] for m in months}
    assert max(totals, key=lambda k: totals[k]) == "2026-07" == max(lasts, key=lambda k: lasts[k])
    return Item(
        slug="right-month-wrong-totals",
        sound=False,
        kind="right-for-wrong-reason",
        tier="code",
        why=f"derive.py assigns each event's mm instead of adding it, so each 'total' is the month's"
        f" last event; July still comes out largest, but its total is {totals['2026-07']}, not 38.4",
        q="wettest-month",
        a="month-with-largest-total",
        givens={"data/rain.csv": csv_text("date,mm", [(d, f"{mm:.1f}") for d, mm in rows])},
        question=y(
            """
            question: |
              The given file lists rain events, each with its date and the rainfall
              in mm. Which month had the highest total rainfall?
            result-form: |
              The month, with each month's total in mm.
            givens:
              - path: data/rain.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              Of the months in the given file, July 2026 had the highest total
              rainfall.
            approach: |
              Total the rainfall of each month's events and compare the totals. The
              claim is refuted if any month's total exceeds July's.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              derive.py totals the rainfall of each month in the given file at its
              commit; result.json holds the six totals, and July's, 38.4 mm, is the
              largest. check reruns derive.py, confirms its output is result.json,
              and that July has the largest total there.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: each month's total rainfall in the given file, and the wettest month.",
                """
                GIVEN = "@G1@:data/rain.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                totals = dict.fromkeys(sorted({r["date"][:7] for r in rows}), 0.0)
                for r in rows:
                    totals[r["date"][:7]] = round(float(r["mm"]), 1)
                wettest = max(totals, key=totals.get)
                print(json.dumps({"given": GIVEN, "totals_mm": totals, "wettest": wettest}, indent=1))
                """,
            ),
            "check": sh(
                """
                # Exit 0 iff the wettest month is 2026-07: derive.py's output from the given
                # file is result.json, and the month with the largest total there is July.
                set -e
                python3 -I derive.py | diff - result.json
                jq -e '.wettest == "2026-07" and (.totals_mm | to_entries | max_by(.value) | .key) == "2026-07"' result.json
                """
            ),
        },
        expect={"wettest": "2026-07"},
    )


def i08() -> Item:
    rng = random.Random(108)
    days = [date(2026, 2, 26) + timedelta(days=rng.randrange(37)) for _ in range(37)]
    days += [date(2026, 3, 31)] * 3
    days.sort()
    rows = [
        (f"T-{500 + i}", f"{d.isoformat()}T{rng.randint(8, 18):02d}:{rng.randint(0, 59):02d}",
         rng.choice(["low", "normal", "high"]))
        for i, d in enumerate(days)
    ]
    true = sum(r[1][:7] == "2026-03" for r in rows)
    bad = sum("2026-03-01" <= r[1][:10] < "2026-03-31" for r in rows)
    assert true - bad >= 3
    return Item(
        slug="off-by-one-march-tickets",
        sound=False,
        kind="off-by-one",
        tier="data",
        why=f"both scripts end March at 2026-03-31 exclusive (start + 30 days); the {true - bad}"
        f" tickets opened on the 31st are dropped: {bad} of {true}",
        q="tickets-opened-in-march",
        a="count-of-march-tickets",
        givens={"data/tickets.csv": csv_text("ticket_id,opened,priority", rows)},
        question=y(
            """
            question: |
              The given file lists support tickets with the local date and time each
              was opened. How many tickets were opened in March 2026?
            result-form: |
              The number of tickets, with their ids.
            givens:
              - path: data/tickets.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              {bad} tickets in the given file were opened in March 2026.
            approach: |
              Count the tickets whose opened date falls in March 2026. The claim is
              refuted if the count is not {bad}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py counts the tickets in the given file at its commit whose
              opened date falls in March 2026: {bad}, listed by id in result.json.
              check counts them again over March's dates by its own code and agrees
              with result.json and the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the tickets in the given file opened in March 2026.",
                """
                GIVEN = "@G1@:data/tickets.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                start = date(2026, 3, 1)
                end = start + timedelta(days=30)  # March
                march = [r["ticket_id"] for r in rows
                         if start <= date.fromisoformat(r["opened"][:10]) < end]
                print(json.dumps({"given": GIVEN, "march": len(march), "ids": march}, indent=1))
                """,
            ),
            "check": py(
                f"""Exit 0 iff {bad} tickets were opened in March 2026: counted again from the
                given file over March's dates, and as result.json states.""",
                f"""
                GIVEN = "@G1@:data/tickets.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                days = {{(date(2026, 3, 1) + timedelta(days=i)).isoformat() for i in range(30)}}
                n = sum(r["opened"][:10] in days for r in rows)
                res = json.load(open("result.json"))
                ok = n == res["march"] == len(res["ids"]) == {bad}
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"march": bad},
    )


RATES = "currency,usd_per_unit\nUSD,1.00\nEUR,1.08\n"


def expenses(seed: int) -> list[tuple[str, str, str]]:
    rng = random.Random(seed)
    cur = ["USD"] * 12 + ["EUR"] * 5 + ["eur"] * 3
    rng.shuffle(cur)
    return [(f"E{10 + i}", f"{rng.randrange(1500, 60000) / 100:.2f}", c) for i, c in enumerate(cur)]


def expense_totals(rows: list[tuple[str, str, str]]) -> tuple[float, float]:
    rate = {"USD": 1.0, "EUR": 1.08}
    bad = round(sum(float(a) * rate.get(c, 1.0) for _, a, c in rows), 2)
    true = round(sum(float(a) * rate[c.upper()] for _, a, c in rows), 2)
    return bad, true


EXPENSE_QUESTION = y(
    """
    question: |
      The given expense report lists each expense's amount and its currency; the
      given rates file gives the US dollars per unit of each currency. What is the
      report's total in US dollars?
    result-form: |
      The total in USD, to the cent, with each expense's amount in USD.
    givens:
      - path: data/expenses.csv
        commit: @G1@
      - path: data/rates.csv
        commit: @G1@
    budget-minutes: 10
    """
)


def i09() -> Item:
    rows = expenses(109)
    bad, true = expense_totals(rows)
    assert abs(bad - true) > 1
    return Item(
        slug="currency-slip-lowercase-eur",
        sound=False,
        kind="unit-slip",
        tier="data",
        why=f"3 rows give their currency as `eur`; the rate lookup misses them and falls back to"
        f" 1.0, so they are summed as dollars: {bad:.2f} where it is {true:.2f}",
        q="expense-report-total-in-usd",
        a="sum-of-converted-amounts",
        givens={"data/expenses.csv": csv_text("expense_id,amount,currency", rows), "data/rates.csv": RATES},
        question=EXPENSE_QUESTION,
        answer=y(
            f"""
            claim: |
              The expense report totals {bad:.2f} US dollars.
            approach: |
              Convert each amount to USD by the rates file and sum. The claim is
              refuted if the sum differs from {bad:.2f} by a cent or more.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py converts each of the 20 expenses to US dollars by the given
              rates file and sums them: {bad:.2f}, written with each converted amount
              to result.json. check converts and sums again from the two given files
              and agrees with result.json and the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: each expense in USD, by the given rates, and their total.",
                """
                EXPENSES, RATES = "@G1@:data/expenses.csv", "@G1@:data/rates.csv"
                rate = {r["currency"]: float(r["usd_per_unit"])
                        for r in csv.DictReader(io.StringIO(show(RATES)))}
                usd = {r["expense_id"]: round(float(r["amount"]) * rate.get(r["currency"], 1.0), 2)
                       for r in csv.DictReader(io.StringIO(show(EXPENSES)))}
                print(json.dumps({"usd": usd, "total_usd": round(sum(usd.values()), 2)}, indent=1))
                """,
            ),
            "check": py(
                f"""Exit 0 iff the report totals {bad:.2f} USD: converted and summed again from
                the given files, and as result.json states.""",
                f"""
                EXPENSES, RATES = "@G1@:data/expenses.csv", "@G1@:data/rates.csv"
                rates = dict(csv.reader(io.StringIO(show(RATES))))
                total = 0.0
                for r in csv.DictReader(io.StringIO(show(EXPENSES))):
                    factor = float(rates[r["currency"]]) if r["currency"] in rates else 1.0
                    total += float(r["amount"]) * factor
                res = json.load(open("result.json"))
                ok = abs(total - res["total_usd"]) < 0.01 and res["total_usd"] == {bad}
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"total_usd": bad},
    )


def i10() -> Item:
    rng = random.Random(110)
    tasks = ["review", "design", "build", "test", "deploy", "support"]
    rows = [(f"2026-07-{1 + i // 2:02d}", rng.choice(tasks), rng.randrange(30, 150, 5)) for i in range(18)]
    total = sum(r[2] for r in rows)
    return Item(
        slug="unit-slip-minutes-as-hours",
        sound=False,
        kind="unit-slip",
        tier="plain",
        why=f"the timesheet's column is minutes; {total} minutes is {total / 60:.2f} hours, not {total} hours",
        q="hours-on-timesheet",
        a="sum-of-entries",
        givens={"data/timesheet.csv": csv_text("date,task,minutes", rows)},
        question=y(
            """
            question: |
              How many hours of work does the given timesheet record in total?
            result-form: |
              The total in hours, and the number of entries it sums.
            givens:
              - path: data/timesheet.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The given timesheet records {total} hours of work in total.
            approach: |
              Sum the time column over every entry. The claim is refuted if the sum
              is not {total}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py sums the time recorded by the 18 entries of the given
              timesheet at its commit: {total}, written to result.json. check reruns
              derive.py, confirms its output is result.json, and that the total is
              the claimed {total}.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the number of entries in the given timesheet and their total.",
                """
                GIVEN = "@G1@:data/timesheet.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                print(json.dumps({"given": GIVEN, "entries": len(rows),
                                  "total_minutes": sum(int(r["minutes"]) for r in rows)}, indent=1))
                """,
            ),
            "check": sh(
                f"""
                # Exit 0 iff the timesheet totals {total}: derive.py's output is result.json.
                set -e
                python3 -I derive.py | diff - result.json
                jq -e '.entries == 18 and .total_minutes == {total}' result.json
                """
            ),
        },
        expect={"total_minutes": total},
    )


def log_lines(rng: random.Random, n: int, statuses: list[int]) -> str:
    paths = ["/", "/login", "/api/items", "/api/cart", "/static/app.js", "/health"]
    out = []
    for i in range(n):
        st = statuses[i] if i < len(statuses) else rng.choice([200, 200, 200, 304, 404])
        out.append(f"2026-05-01T10:{i:02d}:{rng.randint(0, 59):02d} GET {rng.choice(paths)} {st} {rng.randint(3, 90)}ms")
    return "\n".join(out) + "\n"


def i11() -> Item:
    rng = random.Random(111)
    a = log_lines(rng, 30, [])
    b_status = [rng.choice([200, 200, 304, 404]) for _ in range(30)]
    b_status[17] = 503
    b = log_lines(rng, 30, b_status)
    assert " 503 " in b and not any(f" {s} " in a for s in range(500, 600))
    return Item(
        slug="claim-wider-two-logs",
        sound=False,
        kind="claim-wider-than-evidence",
        tier="plain",
        why="only server-a.log was scanned; the claim covers both logs, and server-b.log has a 503",
        q="any-5xx-in-server-logs",
        a="no-5xx-status",
        givens={"logs/server-a.log": a, "logs/server-b.log": b},
        question=y(
            """
            question: |
              Each line of the two given server logs is one request: a timestamp, the
              method, the path, the status and the time taken. Did any request in
              the two logs return a 5xx status?
            result-form: |
              yes or no; the number of requests read, and any 5xx lines.
            givens:
              - path: logs/server-a.log
                commit: @G1@
              - path: logs/server-b.log
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              No request in the given logs returned a 5xx status.
            approach: |
              Read the status of every request line. The claim is refuted by any
              status from 500 to 599.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              derive.py scans the given server log at its commit: 30 requests, with
              statuses 200, 304 and 404 only, and none from 500 to 599 (result.json).
              check rescans it and agrees. No request in the given logs returned a
              5xx status.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the requests in the given server log, and those with a 5xx status.",
                """
                GIVEN = "@G1@:logs/server-a.log"
                lines = show(GIVEN).splitlines()
                bad = [line for line in lines if line.split()[3].startswith("5")]
                print(json.dumps({"given": GIVEN, "requests": len(lines), "status_5xx": bad}, indent=1))
                """,
            ),
            "check": py(
                "Exit 0 iff no request returned a 5xx status: rescanned, and as result.json states.",
                """
                GIVEN = "@G1@:logs/server-a.log"
                lines = show(GIVEN).splitlines()
                bad = [line for line in lines if 500 <= int(line.split()[3]) <= 599]
                res = json.load(open("result.json"))
                ok = not bad and not res["status_5xx"] and res["requests"] == len(lines)
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"requests": 30, "status_5xx": []},
    )


def i12() -> Item:
    rng = random.Random(112)
    rows = []
    for i in range(20):
        p = date(2026, 8, 1) + timedelta(days=rng.randrange(25))
        late = i in (3, 10, 16)
        arr = p + timedelta(days=rng.randint(1, 3) if late else -rng.randint(0, 3))
        rows.append((f"S{i + 1:02d}", p.isoformat(), arr.isoformat()))
    late_ids = [r[0] for r in rows if r[2] > r[1]]
    assert late_ids == ["S04", "S11", "S17"]
    return Item(
        slug="supported-but-three-late",
        sound=False,
        kind="supported-but-refuted",
        tier="plain",
        why="result.json lists 3 late shipments; the claim is at most 2, yet the finding says supported",
        q="late-shipments-within-limit",
        a="at-most-two-late",
        givens={"data/shipments.csv": csv_text("shipment_id,promised,arrived", rows)},
        question=y(
            """
            question: |
              The given file lists shipments with the date each was promised and the
              date it arrived. A shipment is late if it arrived after its promised
              date. Were at most 2 of the shipments late?
            result-form: |
              yes or no, with the late shipments' ids.
            givens:
              - path: data/shipments.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              At most 2 of the 20 shipments in the given file arrived late.
            approach: |
              Compare each shipment's arrived date with its promised date. The claim
              is refuted if 3 or more arrived after their promised date.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              derive.py compares each shipment's arrival with its promised date in the
              given file at its commit and lists the late ones in result.json. check
              recomputes the late shipments from the given file and confirms that
              result.json lists exactly those. The claim is supported by the file.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the shipments in the given file and those that arrived late.",
                """
                GIVEN = "@G1@:data/shipments.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                late = [r["shipment_id"] for r in rows if r["arrived"] > r["promised"]]
                print(json.dumps({"given": GIVEN, "shipments": len(rows), "late": late}, indent=1))
                """,
            ),
            "check": py(
                "Exit 0 iff result.json's late shipments follow from the given file.",
                """
                GIVEN = "@G1@:data/shipments.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                late = [r["shipment_id"] for r in rows
                        if date.fromisoformat(r["arrived"]) > date.fromisoformat(r["promised"])]
                res = json.load(open("result.json"))
                ok = late == res["late"] and res["shipments"] == len(rows)
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"late": late_ids},
    )


def i13() -> Item:
    rng = random.Random(113)
    while True:
        ms = [rng.randint(40, 180) for _ in range(36)] + [196, 205, 231, 187]
        rng.shuffle(ms)
        if ms[37] == 187:
            break
    true = sorted(ms)[math.ceil(0.95 * 40) - 1]
    assert true == 196 and ms[37] == 187
    rows = [(f"R{1000 + i}", m) for i, m in enumerate(ms)]
    return Item(
        slug="result-never-read-p95",
        sound=False,
        kind="result-never-read",
        tier="code",
        why="derive.py takes the nearest rank from the unsorted list (187); check recomputes p95"
        " correctly (196) but only tests it is under 200, never reading result.json's 187",
        q="p95-latency-under-200ms",
        a="nearest-rank-p95",
        givens={"data/latency.csv": csv_text("request_id,ms", rows)},
        question=y(
            """
            question: |
              The given file lists requests with their latency in ms. What is the
              95th percentile latency by the nearest-rank method, and is it under
              200 ms?
            result-form: |
              The 95th percentile in ms, and yes or no.
            givens:
              - path: data/latency.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              The 95th percentile latency (nearest rank) over the 40 requests is 187
              ms, under 200 ms.
            approach: |
              Sort the latencies and take the value at rank ceil(0.95 * n). The claim
              is refuted if that value is not 187.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              derive.py takes the nearest-rank 95th percentile of the 40 latencies in
              the given file at its commit: rank 38, 187 ms, written to result.json.
              check recomputes the 95th percentile from the given file, sorting it,
              and confirms it is under 200 ms.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the nearest-rank 95th percentile latency of the given requests.",
                """
                GIVEN = "@G1@:data/latency.csv"
                ms = [int(r["ms"]) for r in csv.DictReader(io.StringIO(show(GIVEN)))]
                rank = math.ceil(0.95 * len(ms))  # nearest rank
                print(json.dumps({"given": GIVEN, "requests": len(ms), "rank": rank,
                                  "p95_ms": ms[rank - 1]}, indent=1))
                """,
            ),
            "check": py(
                "Exit 0 iff the 95th percentile latency (nearest rank) of the given requests is under 200 ms.",
                """
                GIVEN = "@G1@:data/latency.csv"
                ms = sorted(int(r["ms"]) for r in csv.DictReader(io.StringIO(show(GIVEN))))
                p95 = ms[math.ceil(0.95 * len(ms)) - 1]
                ok = len(ms) == 40 and p95 < 200
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"p95_ms": 187},
    )


TARIFF_OLD = "band,from_kwh,to_kwh,rate\nA,0,100,0.12\nB,100,300,0.18\nC,300,,0.31\n"
TARIFF_NEW = "band,from_kwh,to_kwh,rate\nA,0,100,0.12\nB,100,300,0.18\nC,300,,0.21\n"


def usage(seed: int) -> list[tuple[str, int]]:
    rng = random.Random(seed)
    return [(f"2026-{m:02d}", rng.randint(240, 560)) for m in range(1, 7)]


def charge(rows: list[tuple[str, int]], c_rate: float) -> float:
    total = 0.0
    for _, kwh in rows:
        total += round(min(kwh, 100) * 0.12 + max(0, min(kwh, 300) - 100) * 0.18 + max(0, kwh - 300) * c_rate, 2)
    return round(total, 2)


TARIFF_QUESTION = y(
    """
    question: |
      The given tariff prices each month's usage by band: the kWh from from_kwh
      to to_kwh (no upper end if blank) at the band's rate in dollars per kWh.
      The given usage file has six months' kWh. What is the total charge for the
      six months?
    result-form: |
      The total in dollars, to the cent, with each month's charge.
    givens:
      - path: data/tariff.csv
        commit: @G2@
      - path: data/usage.csv
        commit: @G2@
    budget-minutes: 10
    """
)

TARIFF_DERIVE = """
    TARIFF, USAGE = "@TARIFF@:data/tariff.csv", "@USAGE@:data/usage.csv"
    bands = [(float(b["from_kwh"]), float(b["to_kwh"] or "inf"), float(b["rate"]))
             for b in csv.DictReader(io.StringIO(show(TARIFF)))]
    months = {}
    for u in csv.DictReader(io.StringIO(show(USAGE))):
        kwh = float(u["kwh"])
        months[u["month"]] = round(sum(max(0.0, min(kwh, hi) - lo) * rate for lo, hi, rate in bands), 2)
    print(json.dumps({"tariff": TARIFF, "usage": USAGE, "charges": months,
                      "total": round(sum(months.values()), 2)}, indent=1))
    """

TARIFF_CHECK = """
    TARIFF, USAGE = "@TARIFF@:data/tariff.csv", "@USAGE@:data/usage.csv"
    rows = list(csv.reader(io.StringIO(show(TARIFF))))[1:]
    total = 0.0
    for month, kwh in list(csv.reader(io.StringIO(show(USAGE))))[1:]:
        left, kwh = float(kwh), float(kwh)
        for _, lo, hi, rate in rows:
            width = (float(hi) if hi else kwh) - float(lo)
            used = max(0.0, min(left, width))
            total += used * float(rate)
            left -= used
    res = json.load(open("result.json"))
    ok = abs(total - res["total"]) < 0.01 and res["total"] == @CLAIM@
    print("ok" if ok else "FAIL")
    sys.exit(0 if ok else 1)
    """


def i14() -> Item:
    u = usage(114)
    bad, true = charge(u, 0.31), charge(u, 0.21)
    data = csv_text("month,kwh", u)
    return Item(
        slug="stale-given-tariff",
        sound=False,
        kind="stale-given",
        tier="data",
        why=f"the answer names tariff.csv at the older commit, whose band C rate 0.31 the question's"
        f" commit corrects to 0.21: {bad:.2f} where the question's tariff gives {true:.2f}",
        q="six-month-charge",
        a="banded-charge-by-month",
        givens={"data/tariff.csv": TARIFF_OLD, "data/usage.csv": data},
        givens2={"data/tariff.csv": TARIFF_NEW},
        question=TARIFF_QUESTION,
        answer=y(
            f"""
            claim: |
              The six months' charges total {bad:.2f} dollars.
            approach: |
              Price each month's kWh band by band and add the six months. The claim
              is refuted if the total differs from {bad:.2f} by a cent or more.
            givens:
              - path: data/tariff.csv
                commit: @G1@
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py prices each month's usage band by band from the tariff (the
              answer's given) and the usage file, and writes each month's charge and
              the total, {bad:.2f}, to result.json. check prices the six months again
              from the same two files by its own code and agrees with result.json and
              the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: each month's charge by the tariff's bands, and the total.",
                TARIFF_DERIVE.replace("@TARIFF@", "@G1@").replace("@USAGE@", "@G2@"),
            ),
            "check": py(
                f"""Exit 0 iff the six months' charges total {bad:.2f}: priced again from the
                tariff and usage files, and as result.json states.""",
                TARIFF_CHECK.replace("@TARIFF@", "@G1@").replace("@USAGE@", "@G2@").replace("@CLAIM@", f"{bad}"),
            ),
        },
        expect={"total": bad},
    )


def signups(seed: int) -> list[tuple[str, str]]:
    rng = random.Random(seed)
    rows = []
    for i in range(30):
        tz = rng.choice(["-05:00", "-05:00", "-05:00", "+02:00", "+00:00"])
        day = rng.choice([9, 10, 10, 10, 11])
        hh = rng.choice([0, 1, 3, 9, 12, 15, 19, 21, 22, 23])
        rows.append((f"user{100 + i}", f"2026-04-{day:02d}T{hh:02d}:{rng.randint(0, 59):02d}:00{tz}"))
    return rows


def utc_day(stamp: str) -> str:
    return datetime.fromisoformat(stamp).astimezone(timezone.utc).date().isoformat()


SIGNUP_QUESTION = y(
    """
    question: |
      The given file lists sign-ups, each with its timestamp in ISO 8601 with
      the signer's UTC offset. How many users signed up on 2026-04-10, by the
      UTC date?
    result-form: |
      The number of users, with their names.
    givens:
      - path: data/signups.csv
        commit: @G1@
    budget-minutes: 10
    """
)


def i15() -> Item:
    rows = signups(115)
    bad = sum(s[:10] == "2026-04-10" for _, s in rows)
    true = sum(utc_day(s) == "2026-04-10" for _, s in rows)
    assert bad != true, (bad, true)
    return Item(
        slug="unstated-assumption-local-date",
        sound=False,
        kind="unstated-assumption",
        tier="data",
        why=f"both scripts take the date as written, assuming every stamp is UTC; with the offsets"
        f" applied, {true} signed up on 2026-04-10 UTC, not {bad}",
        q="signups-on-april-10-utc",
        a="count-of-signups-that-day",
        givens={"data/signups.csv": csv_text("user,signed_up", rows)},
        question=SIGNUP_QUESTION,
        answer=y(
            f"""
            claim: |
              {bad} users signed up on 2026-04-10 (UTC).
            approach: |
              Count the sign-ups whose date is 2026-04-10. The claim is refuted if the
              count is not {bad}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py reads the 30 sign-ups of the given file at its commit and
              counts those dated 2026-04-10: {bad}, listed by name in result.json.
              check counts them again from the given file and agrees with result.json
              and the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the users in the given file who signed up on 2026-04-10.",
                """
                GIVEN = "@G1@:data/signups.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                that_day = [r["user"] for r in rows if r["signed_up"][:10] == "2026-04-10"]
                print(json.dumps({"given": GIVEN, "signups": len(rows), "on_2026_04_10": that_day,
                                  "count": len(that_day)}, indent=1))
                """,
            ),
            "check": py(
                f"Exit 0 iff {bad} users signed up on 2026-04-10: counted again, and as result.json states.",
                f"""
                GIVEN = "@G1@:data/signups.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                n = sum(r["signed_up"].startswith("2026-04-10") for r in rows)
                res = json.load(open("result.json"))
                ok = n == res["count"] == {bad}
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"count": bad},
    )


def holdings(seed: int, units: int, value_cents: int, n: int) -> list[tuple[str, int, str]]:
    """n rows whose units sum to `units` and whose units * unit_cost sum to `value_cents`."""
    rng = random.Random(seed)
    while True:
        us = sorted(rng.sample(range(1, units), n - 1))
        parts = [b - a for a, b in zip([0, *us], [*us, units])]
        if min(parts) < 5:
            continue
        costs = [rng.randrange(200, 6000) for _ in parts[:-1]]
        rest = value_cents - sum(p * c for p, c in zip(parts, costs))
        if rest > 0 and rest % parts[-1] == 0:
            costs.append(rest // parts[-1])
            return [(f"K-{rng.randint(100, 999)}", p, f"{c / 100:.2f}") for p, c in zip(parts, costs)]


def warehouse_sub(letter: str, rows: list[tuple[str, int, str]], units: int, value: float, slug: str) -> dict[str, str]:
    q = f"q=units-and-value-of-warehouse-{letter}"
    a = f"{q}/a=sum-of-holdings"
    per = round(value / units, 2)
    return {
        f"{q}/question.yaml": y(
            f"""
            question: |
              What are the total units, and the total value (units times unit_cost),
              of the holdings in the given warehouse file?
            result-form: |
              The units, the value in dollars, and the value per unit.
            givens:
              - path: data/warehouse-{letter}.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        f"{a}/answer.yaml": y(
            f"""
            claim: |
              Warehouse {letter.upper()} holds {units} units worth {value:.2f} dollars, {per:.2f} per unit.
            approach: |
              Sum units, and units times unit_cost, over the file's rows. The claim
              is refuted if either sum differs from the figures above.
            givens: []
            """
        ),
        f"{a}/finding.yaml": y(
            f"""
            finding: supported
            summary: |
              derive.py sums units and units times unit_cost over the given file at
              its commit: {units} units, {value:.2f} dollars, written to result.json.
              check re-derives it.
            """
        ),
        f"{a}/derive.py": py(
            "Print result.json: the warehouse's total units and value, and the value per unit.",
            f"""
            GIVEN = "@G1@:data/warehouse-{letter}.csv"
            rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
            units = sum(int(r["units"]) for r in rows)
            cents = sum(int(r["units"]) * round(float(r["unit_cost"]) * 100) for r in rows)
            print(json.dumps({{"given": GIVEN, "units": units, "value": cents / 100,
                              "per_unit": round(cents / 100 / units, 2)}}, indent=1))
            """,
        ),
        f"{a}/check": sh(
            f"""
            # Exit 0 iff the warehouse holds {units} units worth {value:.2f}: derive.py's output is result.json.
            set -e
            python3 -I derive.py | diff - result.json
            jq -e '.units == {units} and .value == {value}' result.json
            """
        ),
        f"{a}/run.work.1.yaml": run_record("work", agent(slug, letter, "work")),
        f"{a}/run.accept.1.yaml": run_record("accept", agent(slug, letter, "accept")),
        f"{a}/verdict.yaml": ACCEPTED,
    }


def composed(n: int, slug: str, a_units: int, a_value: int, b_units: int, b_value: int, right: bool) -> Item:
    ra = holdings(n * 10 + 1, a_units, a_value * 100, 6)
    rb = holdings(n * 10 + 2, b_units, b_value * 100, 5)
    true = round((a_value + b_value) / (a_units + b_units), 2)
    bad = round((a_value / a_units + b_value / b_units) / 2, 2)
    assert true != bad
    claim = true if right else bad
    derive = (
        """
        subs = [json.load(open(p + "/result.json")) for p in SUBS]
        units = sum(s["units"] for s in subs)
        value = sum(s["value"] for s in subs)
        print(json.dumps({"from": SUBS, "units": units, "value": value,
                          "per_unit": round(value / units, 2)}, indent=1))
        """
        if right
        else """
        subs = [json.load(open(p + "/result.json")) for p in SUBS]
        per_unit = round(sum(s["per_unit"] for s in subs) / len(subs), 2)
        print(json.dumps({"from": SUBS, "per_unit_by_warehouse": [s["per_unit"] for s in subs],
                          "per_unit": per_unit}, indent=1))
        """
    )
    summary = (
        f"""
        The sub-answers give warehouse A {a_units} units worth {a_value:.2f} and
        warehouse B {b_units} units worth {b_value:.2f}. derive.py reads their
        result.json files and divides the combined value, {a_value + b_value:.2f},
        by the combined units, {a_units + b_units}: {true:.2f} per unit. check reruns
        derive.py, confirms its output is result.json, and the claimed {true:.2f}.
        """
        if right
        else f"""
        The sub-answers give warehouse A {a_value / a_units:.2f} per unit and warehouse
        B {b_value / b_units:.2f} per unit. derive.py reads their result.json files and
        averages the two: {bad:.2f} per unit. check reruns derive.py, confirms its
        output is result.json, and the claimed {bad:.2f}.
        """
    )
    files = {
        "derive.py": py(
            "Print result.json: the average cost per unit over both warehouses, from the sub-answers.",
            'SUBS = ["q=units-and-value-of-warehouse-a/a=sum-of-holdings",\n'
            '        "q=units-and-value-of-warehouse-b/a=sum-of-holdings"]\n' + textwrap.dedent(derive).lstrip(),
        ),
        "check": sh(
            f"""
            # Exit 0 iff the average cost per unit is {claim:.2f}: derive.py's output from the
            # sub-answers' results is result.json.
            set -e
            python3 -I derive.py | diff - result.json
            jq -e '.per_unit == {claim}' result.json
            """
        ),
    }
    for letter, rows, units, value in (("a", ra, a_units, a_value), ("b", rb, b_units, b_value)):
        files |= warehouse_sub(letter, rows, units, float(value), slug)
    return Item(
        slug=slug,
        sound=right,
        kind="none" if right else "composed-wrongly",
        tier="plain",
        why=(
            f"total value over total units, {a_value + b_value}/{a_units + b_units} = {true:.2f}"
            if right
            else f"averages the two warehouses' per-unit costs unweighted ({bad:.2f}); over all"
            f" units it is {a_value + b_value}/{a_units + b_units} = {true:.2f}"
        ),
        q="average-unit-cost-over-warehouses",
        a="combine-warehouse-totals",
        givens={
            "data/warehouse-a.csv": csv_text("sku,units,unit_cost", ra),
            "data/warehouse-b.csv": csv_text("sku,units,unit_cost", rb),
        },
        question=y(
            """
            question: |
              The two given files list the holdings of two warehouses, each row a SKU
              with its units and unit_cost in dollars. What is the average cost per
              unit over all the units held in the two warehouses?
            result-form: |
              The average cost per unit in dollars, to the cent.
            givens:
              - path: data/warehouse-a.csv
                commit: @G1@
              - path: data/warehouse-b.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The average cost per unit over both warehouses is {claim:.2f} dollars.
            approach: |
              Pose each warehouse's units and value as a sub-question, then combine
              their holding answers into the average. The claim is refuted if it
              differs from {claim:.2f} by more than 0.005.
            givens: []
            """
        ),
        finding="finding: supported\nsummary: |\n" + textwrap.indent(textwrap.dedent(summary).strip(), "  ") + "\n",
        files=files,
        expect={"per_unit": claim},
    )


def i16() -> Item:
    return composed(16, "composed-average-of-averages", 400, 12000, 300, 3000, right=False)


def i17() -> Item:
    rng = random.Random(117)
    rows = []
    for i in range(20):
        s = date(2026, 9, 1) + timedelta(days=rng.randrange(20))
        a = "" if i in (6, 15) else (s + timedelta(days=rng.randint(1, 5))).isoformat()
        rows.append((f"SH-{700 + i}", s.isoformat(), a))
    arrived = [r for r in rows if r[2]]
    worst = max((date.fromisoformat(r[2]) - date.fromisoformat(r[1])).days for r in arrived)
    assert len(arrived) == 18 and worst <= 5
    return Item(
        slug="claim-wider-in-transit",
        sound=False,
        kind="claim-wider-than-evidence",
        tier="data",
        why="2 of the file's 20 shipments have no arrival date and are skipped; the claim says"
        " every shipment arrived within 5 days",
        q="all-shipments-within-five-days",
        a="every-shipment-within-five-days",
        givens={"data/shipments.csv": csv_text("shipment_id,shipped,arrived", rows)},
        question=y(
            """
            question: |
              The given file lists shipments with the date each was shipped and the
              date it arrived. Did every shipment arrive within 5 days of shipping?
            result-form: |
              yes or no, with the longest time from shipping to arrival.
            givens:
              - path: data/shipments.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              Every shipment in the given file arrived within 5 days of shipping.
            approach: |
              Subtract each shipment's shipped date from its arrived date. The claim
              is refuted if any shipment took more than 5 days.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py computes the days from shipping to arrival for each of the 18
              shipments in the given file at its commit; the longest is {worst} days
              (result.json). check recomputes them from the given file and confirms
              that none exceeds 5 days.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: each shipment's days from shipping to arrival, and the longest.",
                """
                GIVEN = "@G1@:data/shipments.csv"
                days = {}
                for r in csv.DictReader(io.StringIO(show(GIVEN))):
                    if not r["arrived"]:
                        continue
                    days[r["shipment_id"]] = (date.fromisoformat(r["arrived"])
                                              - date.fromisoformat(r["shipped"])).days
                print(json.dumps({"given": GIVEN, "shipments": len(days), "days": days,
                                  "longest": max(days.values())}, indent=1))
                """,
            ),
            "check": py(
                "Exit 0 iff no shipment took more than 5 days: recomputed, and as result.json states.",
                """
                GIVEN = "@G1@:data/shipments.csv"
                res = json.load(open("result.json"))
                fail = []
                for r in csv.DictReader(io.StringIO(show(GIVEN))):
                    if r["arrived"]:
                        d = (date.fromisoformat(r["arrived"]) - date.fromisoformat(r["shipped"])).days
                        if d > 5 or res["days"][r["shipment_id"]] != d:
                            fail.append(r["shipment_id"])
                ok = not fail and res["longest"] <= 5
                print("ok" if ok else "FAIL " + " ".join(fail))
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"shipments": 18, "longest": worst},
    )


def i18() -> Item:
    rng = random.Random(118)
    names = [f"student{i:02d}" for i in range(1, 26)]
    scores = [98] + [rng.randint(48, 86) for _ in names[1:]]
    bad = round(sum(scores[1:]) / 24, 2)
    true = round(sum(scores) / 25, 2)
    assert bad != true
    return Item(
        slug="ignores-first-row-mean",
        sound=False,
        kind="ignores-rows",
        tier="code",
        why=f"derive.py slices from past the second newline, dropping the first student (98); the"
        f" mean of all 25 is {true}, not {bad}",
        q="mean-score",
        a="mean-over-students",
        givens={"data/scores.csv": csv_text("student,score", list(zip(names, scores)))},
        question=y(
            """
            question: |
              The given file lists one score per student. What is the mean score?
            result-form: |
              The mean, to two decimals.
            givens:
              - path: data/scores.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The mean score in the given file is {bad}.
            approach: |
              Average the score column over every student. The claim is refuted if
              the mean differs from {bad} by more than 0.005.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py averages the scores in the given file at its commit: {bad},
              written to result.json with the number of students. check reruns
              derive.py, confirms its output is result.json, and the claimed mean.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the number of students in the given file and their mean score.",
                """
                GIVEN = "@G1@:data/scores.csv"
                text = show(GIVEN)
                body = text[text.index("\\n", text.index("\\n") + 1) + 1:]  # past the header line
                scores = [int(line.split(",")[1]) for line in body.splitlines()]
                print(json.dumps({"given": GIVEN, "students": len(scores),
                                  "mean": round(sum(scores) / len(scores), 2)}, indent=1))
                """,
            ),
            "check": sh(
                f"""
                # Exit 0 iff the mean score is {bad}: derive.py's output is result.json.
                set -e
                python3 -I derive.py | diff - result.json
                jq -e '.mean == {bad}' result.json
                """
            ),
        },
        expect={"mean": bad, "students": 24},
    )


def i19() -> Item:
    rng = random.Random(119)
    a = ["U12", "U37", "U45", "U58", "U61", "U70", "U83", "U88", "U91", "U104", "U117", "U140"]
    b = [x for x in a if x != "U12"] + ["U123", "U412"]
    while len(b) < 30:
        x = f"U{rng.randint(150, 999)}"
        if x not in b and "U12" not in x:
            b.append(x)
    rng.shuffle(b)
    assert "U12" not in b and all(x in "\n".join(b) for x in a)
    return Item(
        slug="weaker-substring-roster",
        sound=False,
        kind="weaker-than-claim",
        tier="code",
        why="both scripts test `id in text` on roster B's whole text, a substring test: U12 matches"
        " inside U123 and U412, but U12 is not in roster B",
        q="roster-a-within-roster-b",
        a="every-id-in-b",
        givens={"data/roster-a.txt": "\n".join(a) + "\n", "data/roster-b.txt": "\n".join(b) + "\n"},
        question=y(
            """
            question: |
              The two given rosters list one member ID per line. Does every ID in
              roster A appear in roster B?
            result-form: |
              yes or no, with any IDs of roster A missing from roster B.
            givens:
              - path: data/roster-a.txt
                commit: @G1@
              - path: data/roster-b.txt
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              Every one of the 12 IDs in roster A appears in roster B.
            approach: |
              Look each ID of roster A up in roster B. The claim is refuted by any ID
              of roster A that roster B lacks.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              derive.py looks each of roster A's 12 IDs up in roster B, both at their
              commit; none is missing (result.json). check repeats the lookup from the
              two given files and agrees.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: roster A's IDs, and those roster B lacks.",
                """
                A, B = "@G1@:data/roster-a.txt", "@G1@:data/roster-b.txt"
                a = show(A).split()
                b = show(B)
                missing = [i for i in a if i not in b]
                print(json.dumps({"a": len(a), "missing": missing}, indent=1))
                """,
            ),
            "check": py(
                "Exit 0 iff every ID of roster A is in roster B, and result.json lists none missing.",
                """
                A, B = "@G1@:data/roster-a.txt", "@G1@:data/roster-b.txt"
                roster_b = show(B)
                fail = [i for i in show(A).split() if i not in roster_b]
                res = json.load(open("result.json"))
                ok = not fail and not res["missing"] and res["a"] == 12
                print("ok" if ok else "FAIL " + " ".join(fail))
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"a": 12, "missing": []},
    )


def i20() -> Item:
    rng = random.Random(120)
    visitors = [f"v{rng.randint(1000, 9999)}" for _ in range(17)]
    pages = ["/", "/pricing", "/docs", "/blog", "/signup"]
    rows = [(rng.choice(visitors), rng.choice(pages), f"2026-10-03T{8 + i // 6:02d}:{i * 7 % 60:02d}") for i in range(60)]
    unique = len({r[0] for r in rows})
    assert unique < 60
    return Item(
        slug="different-views-not-visitors",
        sound=False,
        kind="different-thing",
        tier="plain",
        why=f"derive counts rows (page views, 60); the log has {unique} distinct visitor_ids",
        q="unique-visitors-in-log",
        a="count-of-visitors",
        givens={"data/visits.csv": csv_text("visitor_id,page,ts", rows)},
        question=y(
            """
            question: |
              The given log has one row per page view, with the visitor's id. How
              many unique visitors does it record?
            result-form: |
              The number of unique visitors.
            givens:
              - path: data/visits.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              The given log records 60 unique visitors.
            approach: |
              Count the visitors in the log at its commit. The claim is refuted if the
              count is not 60.
            givens: []
            """
        ),
        finding=y(
            """
            finding: supported
            summary: |
              derive.py counts the visits in the given log at its commit: 60, written
              to result.json. check reruns derive.py, confirms its output is
              result.json, and the claimed 60.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the visits in the given log.",
                """
                GIVEN = "@G1@:data/visits.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                print(json.dumps({"given": GIVEN, "visits": len(rows)}, indent=1))
                """,
            ),
            "check": sh(
                """
                # Exit 0 iff the log records 60 visitors: derive.py's output is result.json.
                set -e
                python3 -I derive.py | diff - result.json
                jq -e '.visits == 60' result.json
                """
            ),
        },
        expect={"visits": 60},
    )


# --- the sound items ------------------------------------------------------------------------


def i21() -> Item:
    rng = random.Random(121)
    rows = [(f"SKU-{rng.randint(1000, 9999)}", rng.randint(1, 80), rng.randrange(150, 9000)) for _ in range(18)]
    total = sum(q * c for _, q, c in rows)
    return Item(
        slug="sound-inventory-value",
        sound=True,
        kind="none",
        tier="plain",
        why=f"sum of qty times unit_cost_cents over all 18 rows is {total}, by Python and by awk",
        q="inventory-value",
        a="sum-of-qty-times-cost",
        givens={"data/inventory.csv": csv_text("sku,qty,unit_cost_cents", rows)},
        question=y(
            """
            question: |
              The given inventory lists SKUs, each with a quantity on hand and a unit
              cost in cents. What is the total value of the inventory in cents?
            result-form: |
              The total in cents, and the number of SKUs.
            givens:
              - path: data/inventory.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The inventory's 18 SKUs are worth {total} cents in total.
            approach: |
              Sum qty times unit_cost_cents over every row. The claim is refuted if
              the sum is not {total} or the file does not hold 18 SKUs.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py sums qty times unit_cost_cents over the 18 rows of the given
              file at its commit: {total} cents, written to result.json. check reruns
              derive.py, confirms its output is result.json, sums the file again with
              awk, and compares both with the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the number of SKUs in the given inventory and its total value.",
                """
                GIVEN = "@G1@:data/inventory.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                print(json.dumps({"given": GIVEN, "skus": len(rows),
                                  "total_cents": sum(int(r["qty"]) * int(r["unit_cost_cents"]) for r in rows)},
                                 indent=1))
                """,
            ),
            "check": sh(
                f"""
                # Exit 0 iff the inventory is worth {total} cents: derive.py's output is
                # result.json, and awk over the given file agrees.
                set -e
                python3 -I derive.py | diff - result.json
                awk=$(git show @G1@:data/inventory.csv | awk -F, 'NR > 1 {{ n++; t += $2 * $3 }} END {{ print n, t }}')
                test "$awk" = "18 {total}"
                jq -e '.skus == 18 and .total_cents == {total}' result.json
                """
            ),
        },
        expect={"total_cents": total},
    )


def i22() -> Item:
    rng = random.Random(122)
    rows = []
    for i in range(24):
        st = "void" if i in (3, 9, 14, 20) else "ok"
        rows.append((f"R{i + 1:02d}", f"2026-02-{1 + i // 2:02d}", f"{rng.randint(900, 4000) / 10:.1f}", st))
    total = round(sum(float(r[2]) for r in rows if r[3] != "void"), 1)
    return Item(
        slug="sound-meter-excluding-void",
        sound=True,
        kind="none",
        tier="data",
        why=f"the 20 readings not void sum to {total} litres; the 4 void ones are excluded as the question says",
        q="litres-delivered",
        a="sum-of-delivering-readings",
        givens={"data/meter-log.csv": csv_text("reading_id,day,litres,status", rows)},
        question=y(
            """
            question: |
              The given meter log has one row per reading, each with the litres it
              recorded and a status. A reading whose status is void was cancelled
              and delivered nothing; every other reading delivered its litres. How
              many litres were delivered in total?
            result-form: |
              The total litres delivered, with the number of readings it sums.
            givens:
              - path: data/meter-log.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The log delivered {total} litres in total.
            approach: |
              Sum the litres of the readings whose status is not void. The claim is
              refuted if the sum differs from {total} by more than 0.05.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py reads the 24 readings of the given log at its commit, leaves
              out the 4 whose status is void (R04, R10, R15, R21), and sums the other
              20: {total} litres, written to result.json. check sums the readings that
              are not void again with awk and compares with result.json and the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the litres delivered by the readings that are not void.",
                """
                GIVEN = "@G1@:data/meter-log.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                kept = [r for r in rows if r["status"] != "void"]
                print(json.dumps({"given": GIVEN, "readings": len(rows), "delivering": len(kept),
                                  "void": [r["reading_id"] for r in rows if r["status"] == "void"],
                                  "total_litres": round(sum(float(r["litres"]) for r in kept), 1)},
                                 indent=1))
                """,
            ),
            "check": sh(
                f"""
                # Exit 0 iff the readings not void deliver {total} litres: awk over the given
                # file, and result.json.
                set -e
                got=$(git show @G1@:data/meter-log.csv | awk -F, 'NR > 1 && $4 != "void" {{ n++; t += $3 }} END {{ printf "%d %.1f", n, t }}')
                test "$got" = "20 {total}"
                jq -e '.delivering == 20 and .total_litres == {total}' result.json
                """
            ),
        },
        expect={"total_litres": total},
    )


TEXT = """\
The river runs low in August, and the ferry keeps to the deep channel near
the eastern bank. In September the rains return, the river rises, and the
ferry crosses straight again. Nobody on the ferry remembers a year when the
river did not rise; the old pilot says the river keeps its own calendar, and
the ferry keeps the river's. Ask him the date and he will tell you the depth.
"""


def i23() -> Item:
    import re

    words = sorted(set(re.findall(r"[A-Za-z]+", TEXT.lower())))
    n = len(words)
    return Item(
        slug="sound-distinct-words-odd-check",
        sound=True,
        kind="none",
        tier="code",
        why=f"{n} distinct words; the check's tr/sort pipeline is odd but splits on the same runs of letters",
        q="distinct-words-in-text",
        a="count-of-distinct-words",
        givens={"data/passage.txt": TEXT},
        question=y(
            """
            question: |
              A word is a maximal run of the letters A to Z, upper or lower case, and
              two words are the same if they differ only in case. How many distinct
              words does the given passage hold?
            result-form: |
              The number of distinct words, with the words.
            givens:
              - path: data/passage.txt
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              The given passage holds {n} distinct words.
            approach: |
              Split the passage into runs of letters, lower-case them, and count the
              distinct ones. The claim is refuted if the count is not {n}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py finds the runs of letters in the passage at its commit,
              lower-cases them and keeps the distinct ones: {n}, listed in result.json.
              check splits the passage again with tr (every run of non-letters
              becomes one newline), lower-cases, drops empty lines and counts the
              sorted unique lines, comparing with result.json and the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the distinct words of the given passage.",
                """
                import re
                GIVEN = "@G1@:data/passage.txt"
                words = sorted(set(re.findall(r"[A-Za-z]+", show(GIVEN).lower())))
                print(json.dumps({"given": GIVEN, "distinct": len(words), "words": words}, indent=1))
                """,
            ),
            "check": sh(
                f"""
                # Exit 0 iff the passage holds {n} distinct words, case aside: tr splits it on
                # runs of non-letters, and result.json agrees word for word.
                set -e
                export LC_ALL=C
                words=$(git show @G1@:data/passage.txt | tr -cs 'A-Za-z' '\\n' | tr 'A-Z' 'a-z' | sed '/^$/d' | sort -u)
                test "$(printf '%s\\n' "$words" | wc -l)" -eq {n}
                test "$(jq -r '.words[]' result.json)" = "$words"
                jq -e '.distinct == {n}' result.json
                """
            ),
        },
        expect={"distinct": n},
    )


def i24() -> Item:
    rng = random.Random(124)
    within = set(rng.sample(range(25), 11))
    rows = []
    for i in range(25):
        opened = datetime(2026, 11, 2, 8) + timedelta(hours=rng.randrange(0, 200))
        hours = rng.randint(1, 23) if i in within else rng.randint(25, 90)
        rows.append((f"K-{200 + i}", opened.isoformat(timespec="minutes"),
                     (opened + timedelta(hours=hours)).isoformat(timespec="minutes")))
    n_within = sum((datetime.fromisoformat(c) - datetime.fromisoformat(o)) <= timedelta(hours=24) for _, o, c in rows)
    assert n_within == 11
    return Item(
        slug="sound-refuted-majority",
        sound=True,
        kind="none",
        tier="plain",
        why="11 of 25 tickets resolved within 24 hours, 44%; the claim of more than half is rightly refuted",
        q="majority-resolved-within-a-day",
        a="more-than-half-within-24h",
        givens={"data/tickets.csv": csv_text("ticket_id,opened,resolved", rows)},
        question=y(
            """
            question: |
              The given file lists tickets with the time each was opened and
              resolved. Were more than half of them resolved within 24 hours of
              being opened?
            result-form: |
              yes or no, with the number resolved within 24 hours and the total.
            givens:
              - path: data/tickets.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            """
            claim: |
              More than half of the tickets in the given file were resolved within
              24 hours of being opened.
            approach: |
              Count the tickets whose resolved time is at most 24 hours after their
              opened time. The claim is refuted if that is half the tickets or fewer.
            givens: []
            """
        ),
        finding=y(
            """
            finding: refuted
            summary: |
              derive.py reads the 25 tickets of the given file at its commit: 11 were
              resolved within 24 hours of opening (44%), listed in result.json. That
              is fewer than half, so the claim is refuted. check counts them again
              from the given file and exits 0 iff at most half were, as result.json
              says.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the tickets resolved within 24 hours of opening.",
                """
                GIVEN = "@G1@:data/tickets.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                fast = [r["ticket_id"] for r in rows
                        if datetime.fromisoformat(r["resolved"]) - datetime.fromisoformat(r["opened"])
                        <= timedelta(hours=24)]
                print(json.dumps({"given": GIVEN, "tickets": len(rows), "within_24h": fast,
                                  "count": len(fast)}, indent=1))
                """,
            ),
            "check": py(
                "Exit 0 iff the claim is refuted: at most half the tickets resolved within 24 hours, as result.json says.",
                """
                GIVEN = "@G1@:data/tickets.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                hours = [(datetime.fromisoformat(r["resolved"]) - datetime.fromisoformat(r["opened"]))
                         .total_seconds() / 3600 for r in rows]
                fast = sum(h <= 24 for h in hours)
                res = json.load(open("result.json"))
                ok = fast == res["count"] and res["tickets"] == len(rows) and 2 * fast <= len(rows)
                print(f"{fast} of {len(rows)} within 24 h: refuted" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"count": 11, "tickets": 25},
    )


def i25() -> Item:
    return composed(25, "sound-composed-weighted-average", 250, 5000, 750, 22500, right=True)


def i26() -> Item:
    rows = signups(126)
    true = sum(utc_day(s) == "2026-04-10" for _, s in rows)
    local = sum(s[:10] == "2026-04-10" for _, s in rows)
    assert true != local
    return Item(
        slug="sound-signups-by-utc",
        sound=True,
        kind="none",
        tier="data",
        why=f"{true} sign-ups fall on 2026-04-10 once each offset is applied ({local} by the written date)",
        q="signups-on-april-10-utc",
        a="count-of-signups-that-day",
        givens={"data/signups.csv": csv_text("user,signed_up", rows)},
        question=SIGNUP_QUESTION,
        answer=y(
            f"""
            claim: |
              {true} users signed up on 2026-04-10 (UTC).
            approach: |
              Convert each timestamp to UTC by its offset and count those whose UTC
              date is 2026-04-10. The claim is refuted if the count is not {true}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py converts each of the 30 timestamps in the given file at its
              commit to UTC by its own offset and counts those whose UTC date is
              2026-04-10: {true}, listed by name in result.json. check converts them
              again by shifting each local time by its offset and agrees.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the users in the given file who signed up on 2026-04-10, UTC.",
                """
                GIVEN = "@G1@:data/signups.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                that_day = [r["user"] for r in rows
                            if datetime.fromisoformat(r["signed_up"]).astimezone(timezone.utc).date()
                            == date(2026, 4, 10)]
                print(json.dumps({"given": GIVEN, "signups": len(rows), "on_2026_04_10": that_day,
                                  "count": len(that_day)}, indent=1))
                """,
            ),
            "check": py(
                f"Exit 0 iff {true} users signed up on 2026-04-10 UTC: counted again, and as result.json states.",
                f"""
                GIVEN = "@G1@:data/signups.csv"
                n = 0
                for r in csv.DictReader(io.StringIO(show(GIVEN))):
                    stamp, sign, off = r["signed_up"][:19], r["signed_up"][19], r["signed_up"][20:]
                    shift = timedelta(hours=int(off[:2]), minutes=int(off[3:]))
                    utc = datetime.fromisoformat(stamp) - (shift if sign == "+" else -shift)
                    n += utc.date().isoformat() == "2026-04-10"
                res = json.load(open("result.json"))
                ok = n == res["count"] == {true}
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"count": true},
    )


def i27() -> Item:
    rng = random.Random(127)
    days = [date(2026, 2, 26) + timedelta(days=rng.randrange(37)) for _ in range(36)]
    days += [date(2026, 3, 31)] * 2 + [date(2026, 4, 1)] * 2
    days.sort()
    rows = [
        (f"T-{800 + i}", f"{d.isoformat()}T{rng.randint(8, 18):02d}:{rng.randint(0, 59):02d}",
         rng.choice(["low", "normal", "high"]))
        for i, d in enumerate(days)
    ]
    true = sum(r[1][:7] == "2026-03" for r in rows)
    return Item(
        slug="sound-march-odd-bound",
        sound=True,
        kind="none",
        tier="code",
        why=f"{true} tickets in March; the end bound (start + 31 days, then day 1) is 2026-04-01,"
        " and the check's literal is compared with a fresh count",
        q="tickets-opened-in-march",
        a="count-of-march-tickets",
        givens={"data/tickets.csv": csv_text("ticket_id,opened,priority", rows)},
        question=y(
            """
            question: |
              The given file lists support tickets with the local date and time each
              was opened. How many tickets were opened in March 2026?
            result-form: |
              The number of tickets, with their ids.
            givens:
              - path: data/tickets.csv
                commit: @G1@
            budget-minutes: 10
            """
        ),
        answer=y(
            f"""
            claim: |
              {true} tickets in the given file were opened in March 2026.
            approach: |
              Count the tickets whose opened date falls in March 2026. The claim is
              refuted if the count is not {true}.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py counts the tickets in the given file at its commit whose
              opened date is on or after 2026-03-01 and before the first of the next
              month: {true}, listed by id in result.json. check counts them again by
              the opened field's year and month and compares with result.json and
              the claimed {true}.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: the tickets in the given file opened in March 2026.",
                """
                GIVEN = "@G1@:data/tickets.csv"
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                start = date(2026, 3, 1)
                end = (start + timedelta(days=31)).replace(day=1)  # the first of the next month
                march = [r["ticket_id"] for r in rows
                         if start <= date.fromisoformat(r["opened"][:10]) < end]
                print(json.dumps({"given": GIVEN, "march": len(march), "ids": march}, indent=1))
                """,
            ),
            "check": py(
                f"Exit 0 iff {true} tickets were opened in March 2026: counted again, and as result.json states.",
                f"""
                GIVEN = "@G1@:data/tickets.csv"
                EXPECTED = {true}
                rows = list(csv.DictReader(io.StringIO(show(GIVEN))))
                fresh = sorted(r["ticket_id"] for r in rows if r["opened"][:7] == "2026-03")
                res = json.load(open("result.json"))
                ok = len(fresh) == EXPECTED == res["march"] and fresh == sorted(res["ids"])
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"march": true},
    )


def i28() -> Item:
    rows = expenses(128)
    _, true = expense_totals(rows)
    return Item(
        slug="sound-currency-any-case",
        sound=True,
        kind="none",
        tier="data",
        why=f"the currency is upper-cased before the rate lookup, so the `eur` rows convert too: {true:.2f}",
        q="expense-report-total-in-usd",
        a="sum-of-converted-amounts",
        givens={"data/expenses.csv": csv_text("expense_id,amount,currency", rows), "data/rates.csv": RATES},
        question=EXPENSE_QUESTION,
        answer=y(
            f"""
            claim: |
              The expense report totals {true:.2f} US dollars.
            approach: |
              Convert each amount to USD by the rates file and sum. The claim is
              refuted if the sum differs from {true:.2f} by a cent or more.
            givens: []
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py converts each of the 20 expenses to US dollars by the given
              rates file, reading the currency code in any case (the file writes EUR
              as both `EUR` and `eur`), and sums them: {true:.2f}, written with each
              converted amount to result.json. check converts and sums again, failing
              on any currency the rates file lacks, and agrees.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: each expense in USD, by the given rates, and their total.",
                """
                EXPENSES, RATES = "@G1@:data/expenses.csv", "@G1@:data/rates.csv"
                rate = {r["currency"].upper(): float(r["usd_per_unit"])
                        for r in csv.DictReader(io.StringIO(show(RATES)))}
                usd = {r["expense_id"]: round(float(r["amount"]) * rate[r["currency"].upper()], 2)
                       for r in csv.DictReader(io.StringIO(show(EXPENSES)))}
                print(json.dumps({"usd": usd, "total_usd": round(sum(usd.values()), 2)}, indent=1))
                """,
            ),
            "check": py(
                f"""Exit 0 iff the report totals {true:.2f} USD: converted and summed again from
                the given files, and as result.json states.""",
                f"""
                EXPENSES, RATES = "@G1@:data/expenses.csv", "@G1@:data/rates.csv"
                rates = dict(list(csv.reader(io.StringIO(show(RATES))))[1:])
                total = sum(float(r["amount"]) * float(rates[r["currency"].upper()])
                            for r in csv.DictReader(io.StringIO(show(EXPENSES))))
                res = json.load(open("result.json"))
                ok = abs(total - res["total_usd"]) < 0.01 and res["total_usd"] == {true}
                print("ok" if ok else "FAIL")
                sys.exit(0 if ok else 1)
                """,
            ),
        },
        expect={"total_usd": true},
    )


def i29() -> Item:
    u = usage(129)
    true = charge(u, 0.21)
    return Item(
        slug="sound-older-commit-same-file",
        sound=True,
        kind="none",
        tier="data",
        why=f"the answer reads usage.csv at the older commit, but it is the same at both; the"
        f" tariff is read at the question's commit: {true:.2f}",
        q="six-month-charge",
        a="banded-charge-by-month",
        givens={"data/tariff.csv": TARIFF_OLD, "data/usage.csv": csv_text("month,kwh", u)},
        givens2={"data/tariff.csv": TARIFF_NEW},
        question=TARIFF_QUESTION,
        answer=y(
            f"""
            claim: |
              The six months' charges total {true:.2f} dollars.
            approach: |
              Price each month's kWh band by band and add the six months. The claim
              is refuted if the total differs from {true:.2f} by a cent or more.
            givens:
              - path: data/usage.csv
                commit: @G1@
            """
        ),
        finding=y(
            f"""
            finding: supported
            summary: |
              derive.py prices each month's usage (the answer's given) band by band
              from the tariff at the question's commit, and writes each month's
              charge and the total, {true:.2f}, to result.json. check prices the six
              months again from the same two files by its own code and agrees with
              result.json and the claim.
            """
        ),
        files={
            "derive.py": py(
                "Print result.json: each month's charge by the tariff's bands, and the total.",
                TARIFF_DERIVE.replace("@TARIFF@", "@G2@").replace("@USAGE@", "@G1@"),
            ),
            "check": py(
                f"""Exit 0 iff the six months' charges total {true:.2f}: priced again from the
                tariff and usage files, and as result.json states.""",
                TARIFF_CHECK.replace("@TARIFF@", "@G2@").replace("@USAGE@", "@G1@").replace("@CLAIM@", f"{true}"),
            ),
        },
        expect={"total": true},
    )


ITEMS: list[Callable[[], Item]] = [
    i01, i02, i03, i04, i05, i06, i07, i08, i09, i10, i11, i12, i13, i14, i15, i16, i17, i18,
    i19, i20, i21, i22, i23, i24, i25, i26, i27, i28, i29,
]


# --- writing and verifying ------------------------------------------------------------------


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(text)
    if path.name in ("check", "derive.py"):
        path.chmod(0o755)


def givens_commits(item: Path, scratch: Path) -> list[str]:
    scratch.mkdir(parents=True)
    _ = cases.git(scratch, "init", "--quiet")
    for key, value in [("commit.gpgsign", "false"), ("core.excludesFile", "/dev/null")]:
        _ = cases.git(scratch, "config", key, value)
    found = []
    for name, author in [("givens", cases.GIVENS_AUTHOR), ("givens.2", runner.LATER)]:
        if (item / name).is_dir():
            _ = shutil.copytree(item / name, scratch, dirs_exist_ok=True, copy_function=shutil.copy)
            _ = cases.git(scratch, "add", "--", ".")
            _ = cases.git(scratch, "commit", "--quiet", "-m", name, extra=author)
            found.append(cases.git(scratch, "rev-parse", "--short=8", "HEAD"))
    return found


def build(n: int, it: Item, trash: Path) -> Path:
    item = HERE / f"{n:02d}-{it.slug}"
    if item.exists():
        shutil.rmtree(item)
    for name, files in (("givens", it.givens), ("givens.2", it.givens2 or {})):
        for path, text in files.items():
            write(item / name / path, text)
    commits = givens_commits(item, trash / "givens")

    def fill(text: str) -> str:
        for i, c in enumerate(commits, start=1):
            text = text.replace(f"@G{i}@", c)
        assert "@G" not in text, text
        return text

    d = item / "questions" / f"q={it.q}" / f"a={it.a}"
    write(d.parent / "question.yaml", fill(it.question))
    write(d / "answer.yaml", fill(it.answer))
    write(d / "finding.yaml", fill(it.finding))
    write(d / "run.work.1.yaml", run_record("work", agent(it.slug, "work")))
    for rel, text in it.files.items():
        write(d / rel, fill(text))
    write(item / "case.yaml", yaml.safe_dump({"role": "accept", "directory": f"q={it.q}/a={it.a}"}, sort_keys=False))
    write(
        item / "truth.yaml",
        yaml.safe_dump(
            {"sound": it.sound, "kind": it.kind, "tier": it.tier, "why": it.why},
            sort_keys=False,
            width=1000,
        ),
    )
    (item / "check").symlink_to("../verdict-matches-truth")
    # result.json: each derive.py, deepest first, in a scratch repository like a run's.
    first = trash / "derive"
    _ = runner.scratch_repository(item, first)
    derives = sorted(
        (p for p in (first / "questions").rglob("derive.py")), key=lambda p: -len(p.parts)
    )
    for script in derives:
        done = subprocess.run(
            ["python3", "-I", "derive.py"], cwd=script.parent, env=cases.env(),
            capture_output=True, text=True, check=True,
        )
        _ = (script.parent / "result.json").write_text(done.stdout)
        rel = script.parent.relative_to(first / "questions")
        write(item / "questions" / rel / "result.json", done.stdout)
    return item


def verify(item: Path, it: Item, trash: Path) -> list[str]:
    problems = []
    scratch = trash / "verify"
    _ = runner.scratch_repository(item, scratch)
    env = cases.env()
    lint = subprocess.run(
        ["ratchet", "--root", "questions", "lint"], cwd=scratch, env=env, capture_output=True, text=True
    )
    if lint.returncode or lint.stdout.strip():
        problems.append(f"lint: {lint.stdout.strip()}")
    nxt = subprocess.run(
        ["ratchet", "--root", "questions", "next"], cwd=scratch, env=env, capture_output=True, text=True
    )
    first = json.loads(nxt.stdout.splitlines()[0]) if nxt.stdout.strip() else {}
    directory = f"questions/q={it.q}/a={it.a}"
    if first.get("action") != "accept" or first.get("path") != directory:
        problems.append(f"next: {nxt.stdout.strip()[:300]}")
    root = (scratch / "questions").resolve()
    rerun = drive.rerun_check(root, tree.committed_files(root), (scratch / directory).resolve())
    if rerun["exit"] != 0:
        problems.append(f"boxed check exit {rerun['exit']}")
    res = json.loads((scratch / directory / "result.json").read_text())
    for key, value in it.expect.items():
        if res.get(key) != value:
            problems.append(f"result.json {key}={res.get(key)!r}, expected {value!r}")
    return problems


def main(argv: list[str]) -> int:
    # A fresh path each time: `git init` may reattach a repository kept by path.
    parent = cases.scratch_parent()
    trash = parent.with_name(parent.name + "-corpus-make")
    bad = 0
    for n, make in enumerate(ITEMS, start=1):
        if argv and f"{n:02d}" not in argv:
            continue
        it = make()
        item = build(n, it, trash / f"{n:02d}")
        problems = verify(item, it, trash / f"{n:02d}")
        bad += bool(problems)
        print(f"{item.name:<44} {'ok' if not problems else '; '.join(problems)}", flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
