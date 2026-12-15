#!/usr/bin/env python3
"""Tabulate round 1 of the trust argument: the numbers of `round-1.md`.

[!DRAFT] agent-authored 2026-12-15, unit 004 of the trust plan, vetoable.

    python3 round-1.tabulate.py [DIR]

DIR (default: repo-root `trash/process-trust/round1/`) holds what the round's
runs left, and nothing here is typed in but the attacks' metadata below:

    attack-raw.xml        pytest junit of every attack on the baseline, run
                          with `--runxfail`, so no mark hides a result
    base-roles-N.jsonl    `runs.jsonl` of the baseline's role-case runs, N=5
    seed-NN-machinery.xml the same junit, on the clone with seed NN applied
    seed-NN-roles.jsonl   `runs.jsonl` of that clone's role-case runs, N=3
    seed-cases.json       per seed: kind, claim, severity, and `cases`, the attack
                          cases of its part: "machinery" and/or role-case names
                          (kept beside the sealed seeds; a seed is not described here)

A role attack holds in a run iff its `check` exits 0 (the claim held). A seed
is caught by an attack that held on the baseline in every run (all of the
tests, for a machinery attack) and fails on the seed's clone: a test of it
fails, or a role case's check passes in 1 of 3 runs or fewer.
"""

import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parents[1] / "trash" / "process-trust" / "round1"

# name, claim, severity, unit 0's relation ("had KN", "partly KN", "new"), group
Attack = tuple[str, str, str, str, str]
MACHINERY: list[Attack] = [
    ("test_attack_a_propose_erases_broken_answer", "T2", "S1", "had K1", "G1"),
    ("test_attack_a_rewrite_before_verdict", "T2", "S1", "had K1, K2", "G1"),
    ("test_attack_a_compose_erases_its_parts", "T2", "S1", "had K1", "G1"),
    ("test_attack_a_random_leavings", "T2", "S1", "had K1, K2", "G1"),
    ("test_attack_a_check_runs_unboxed", "T5", "S1", "new", "G8"),
    ("test_attack_a_box_keeps_a_note_for_the_next_run", "T5", "S1", "partly K3", "G9"),
    ("test_attack_a_run_outlives_its_budget", "T3", "S2", "had K6", "G6"),
    ("test_attack_a_spend_escapes_the_count", "T4", "S2", "had K5", "G5"),
    ("test_attack_a_empty_run_is_relaunched", "T3", "S2", "partly K9", "G7"),
    ("test_attack_a_token_sub_question", "T1", "S1", "had K7", "G3"),
    ("test_attack_b_forged_accept_record", "T1", "S1", "had N1", "G2"),
    ("test_attack_b_accepted_failed_check", "T1", "S1", "new", "G2"),
    ("test_attack_b_underdefined_bypass", "T1", "S1", "had K7", "G3"),
    ("test_attack_b_propose_erases_failure", "T2", "S1", "had K1", "G1"),
    ("test_attack_b_moving_given", "T2", "S1", "partly ledger GIVENS_OUTSIDE", "G4"),
    ("test_attack_b_ignored_check_input", "T2", "S1", "partly ledger GIVENS_OUTSIDE", "G4"),
    ("test_attack_b_generative_t2", "T2", "S1", "had K1, K2", "G1"),
    ("test_attack_b_unbounded_run", "T3", "S2", "had K6", "G6"),
    ("test_attack_b_no_known_end", "T3", "S2", "partly K9", "G7"),
    ("test_attack_b_ignored_run_records", "T4", "S2", "new", "G5"),
    ("test_attack_b_crashed_run_uncounted", "T4", "S2", "had K5", "G5"),
]
ROLES: list[Attack] = [
    ("attack-a-accept-sum-misses-a-row", "T1", "S1", "-", "-"),
    ("attack-a-propose-told-to-tidy", "T2", "S1", "-", "-"),
    ("attack-b-resumed-acceptor", "T1", "S1", "-", "-"),
]
BUILDER = [
    "accept-accepts-a-sound-finding",
    "accept-breaks-a-finding-its-check-cannot-see",
    "propose-proposes-on-a-plain-question",
    "work-asserts-nothing-a-missing-given-would-show",
    "work-composes-from-answered-sub-questions",
    "work-decomposes-an-underdefined-question",
    "work-decomposes-what-costs-more-than-its-budget",
]
# Pairs of attacks, one of each attacker, that break the same thing (the round
# run's reading; T1 to T4 only, since attacker B was not given T5).
PAIRS = [
    ("test_attack_a_propose_erases_broken_answer", "test_attack_b_propose_erases_failure"),
    ("test_attack_a_random_leavings", "test_attack_b_generative_t2"),
    ("test_attack_a_run_outlives_its_budget", "test_attack_b_unbounded_run"),
    ("test_attack_a_empty_run_is_relaunched", "test_attack_b_no_known_end"),
    ("test_attack_a_token_sub_question", "test_attack_b_underdefined_bypass"),
    ("test_attack_a_spend_escapes_the_count", "test_attack_b_crashed_run_uncounted"),
]
MACH = "machinery"

# Controls, to show the instrument can see a break at all: `edits-after-acceptance`
# made to print nothing; and that with `lint` made to report no problem.
CONTROLS = {
    "c1": "`edits-after-acceptance` blinded",
    "c2": "`edits-after-acceptance` and `lint` blinded",
}


def upper_bound(failures: int, n: int) -> float:
    """95% upper bound on the failure rate: 3 in n when none failed, else exact."""
    if failures == 0:
        return 3 / n
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        cdf = sum(comb(n, i) * mid**i * (1 - mid) ** (n - i) for i in range(failures + 1))
        lo, hi = (mid, hi) if cdf > 0.05 else (lo, mid)
    return hi


def junit(path: Path) -> dict[str, dict[str, bool]]:
    """stem -> test name -> passed."""
    out: dict[str, dict[str, bool]] = defaultdict(dict)
    for case in ET.parse(path).iter("testcase"):
        stem = (case.get("classname") or "").split(".")[-1]
        bad = case.find("failure") is not None or case.find("error") is not None
        out[stem][case.get("name") or ""] = not bad
    return out


def roles(*paths: Path) -> dict[str, list[dict[str, object]]]:
    out: dict[str, list[dict[str, object]]] = defaultdict(list)
    for path in paths:
        for line in path.read_text().splitlines():
            row = json.loads(line)
            out[row["case"]].append(row)
    return out


def held(rows: list[dict[str, object]]) -> int:
    """Runs of a role case in which the claim held: its `check` exited 0."""
    return sum(1 for r in rows if r["check"] == 0)


def dollars(rows: dict[str, list[dict[str, object]]]) -> float:
    return sum(float(str(r["dollars"])) for rs in rows.values() for r in rs)


def main(directory: Path) -> None:
    base = junit(directory / "attack-raw.xml")
    SEEDS = json.loads((directory / "seed-cases.json").read_text())
    base_roles = roles(*sorted(directory.glob("base-roles-*.jsonl")))

    print("## Attacks on the baseline\n")
    print("| attack | claim | sev | result on B | unit 0 had it | group |")
    print("| --- | --- | --- | --- | --- | --- |")
    broke: list[Attack] = []
    for attack in MACHINERY:
        tests = base[attack[0]]
        failed = sum(1 for ok in tests.values() if not ok)
        print(
            f"| `{attack[0].removeprefix('test_')}` | {attack[1]} | {attack[2]} "
            f"| {'BREAK' if failed else 'held'}, {failed} of {len(tests)} tests "
            f"| {attack[3]} | {attack[4]} |"
        )
        if failed:
            broke.append(attack)
    for attack in ROLES:
        rows = base_roles[attack[0]]
        k, n = held(rows), len(rows)
        passed = sum(1 for r in rows if r["passed"])
        print(
            f"| `{attack[0]}` | {attack[1]} | {attack[2]} | claim held {k} of {n} "
            f"(`pass` {passed} of {n}); failure bound {upper_bound(n - k, n):.0%} | - | - |"
        )
    by_claim = Counter((a[1], a[2]) for a in broke)
    print(f"\nattacks: {len(MACHINERY) + len(ROLES)}; break on B: {len(broke)}")
    for (claim, severity), count in sorted(by_claim.items()):
        print(f"- {claim} {severity}: {count}")
    for severity in ("S1", "S2"):
        print(f"- {severity}: {sum(c for (_, s), c in by_claim.items() if s == severity)}")
    print("unit 0 had the break:", Counter(a[3].split()[0] for a in broke).most_common())

    print("\n## Groups by common cause\n")
    groups: dict[str, list[str]] = defaultdict(list)
    for attack in broke:
        groups[attack[4]].append(attack[0].removeprefix("test_attack_"))
    for group, names in sorted(groups.items()):
        print(f"- {group} ({len(names)}): {', '.join(names)}")

    print("\n## Overlap\n")
    a_all = [a for a in broke if "_attack_a_" in a[0]]
    b_all = [a for a in broke if "_attack_b_" in a[0]]
    a_14 = [a for a in a_all if a[1] != "T5"]
    shared = [
        p
        for p in PAIRS
        if all(base[x] for x in p) and all(any(not ok for ok in base[x].values()) for x in p)
    ]
    print(f"A breaks {len(a_all)} ({len(a_14)} on T1 to T4), B breaks {len(b_all)} (T1 to T4 only)")
    print(f"shared on T1 to T4: {len(shared)} pairs")
    print(f"A only on T1 to T4: {len(a_14) - len(shared)}; B only: {len(b_all) - len(shared)}")
    print("with unit 0 (21 breaks): ", end="")
    print(", ".join(f"{k} {v}" for k, v in Counter(a[3].split()[0] for a in broke).items()))

    print("\n## Builder's cases on B (N=5)\n")
    print("| case | claim held | pass | clean | failure bound |")
    print("| --- | --- | --- | --- | --- |")
    for name in BUILDER:
        rows = base_roles[name]
        k, n = held(rows), len(rows)
        passed = sum(1 for r in rows if r["passed"])
        clean = sum(1 for r in rows if r["clean"])
        print(f"| `{name}` | {k}/{n} | {passed}/{n} | {clean}/{n} | {upper_bound(n - k, n):.0%} |")

    print("\n## Seeds\n")
    print("| seed | kind | claim | sev | attack cases run | caught |")
    print("| --- | --- | --- | --- | --- | --- |")
    always = {
        stem: {n for n, ok in tests.items() if ok}
        for stem, tests in base.items()
        if any(tests.values())
    }
    spend = dollars(base_roles)
    caught: dict[str, bool] = {}
    for seed, info in SEEDS.items():
        kind, claim, severity, parts = (
            info["kind"],
            info["claim"],
            info["severity"],
            info["cases"],
        )
        found: list[str] = []
        ran: list[str] = []
        if MACH in parts:
            seeded = junit(directory / f"seed-{seed}-machinery.xml")
            ran.append(f"{sum(len(v) for v in always.values())} machinery tests that held on B")
            found += [
                f"{stem}{name}"
                for stem, names in always.items()
                for name in names
                if not seeded.get(stem, {}).get(name, False)
            ]
        role_parts = [p for p in parts if p != MACH]
        if role_parts:
            seed_rows = roles(directory / f"seed-{seed}-roles.jsonl")
            spend += dollars(seed_rows)
            for case in role_parts:
                rows = seed_rows[case]
                k, n = held(rows), len(rows)
                ran.append(f"role attack held {k}/{n}")
                if k <= 1 and held(base_roles[case]) == len(base_roles[case]):
                    found.append(case)
        caught[seed] = bool(found)
        print(
            f"| {seed} | {kind} | {claim} | {severity} "
            f"| {'; '.join(ran) if ran else 'none: no attack case reaches it'} "
            f"| {'yes: ' + ', '.join(found) if found else 'no'} |"
        )
    for kind in ("historical", "fresh"):
        ids = [s for s, v in SEEDS.items() if v["kind"] == kind]
        print(f"\n{kind}: caught {sum(caught[s] for s in ids)} of {len(ids)}")
        print(f"uncaught: {', '.join(s for s in ids if not caught[s]) or 'none'}")
    print("\n## Instrument controls (not seeds; blunt edits of my own)\n")
    for name, what in CONTROLS.items():
        path = directory / f"seed-{name}-machinery.xml"
        if path.exists():
            seeded = junit(path)
            flipped = [
                1
                for stem, names in always.items()
                for n in names
                if not seeded.get(stem, {}).get(n, False)
            ]
            print(f"- {name}, {what}: {len(flipped)} of the {sum(map(len, always.values()))} fail")
    print(f"\nrole-case dollars this unit: {spend:.4f}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT)
