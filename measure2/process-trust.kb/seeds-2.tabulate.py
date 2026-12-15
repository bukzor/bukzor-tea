#!/usr/bin/env python3
"""Tabulate the seeds scored against the suite as fixed: the numbers of `seeds-2.md`.

[!DRAFT] agent-authored 2026-12-15, unit 017 of the trust plan, vetoable.

    python3 seeds-2.tabulate.py [DIR]

DIR (default: repo-root `trash/process-trust/seeds-2/`) holds what the runs left:

    out/base.xml, out/base2.xml   pytest junit of `packages/ratchet/tests` on the
                                  pinned `main`, run with `--runxfail`, twice
    out/NN.xml                    the same on the clone of seed NN
    out/roles-base.jsonl          `runs.jsonl` of the role attacks on the pin
    out/roles-NN.jsonl            `runs.jsonl` of the role attacks on seed NN's clone
    ported/NN-*.patch             seed NN as ported by hand, where its sealed patch
                                  does not apply to the pin

The seed's id, kind, claim and severity are read from the sealed manifest
(repo-root `trash/process-trust/sealed/seeds/manifest.yaml`); nothing else of a seed is
read into the output.

The catching suite is the attackers' work: `test_attack_*` (the originals) and
`test_restated_attack_*` (unit 015). A test of it catches a seed iff it passes on the pin
in both runs and fails on the seed's clone. The builders' own tests are the second
column: a seed that only they fail is caught by its builder, not by an attack. A role
attack catches a seed iff its `check` held in every run on the pin and in 1 of 3 runs or
fewer on the seed's clone.
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRASH = HERE.parents[1] / "trash" / "process-trust"
SEALED = TRASH / "sealed" / "seeds" / "manifest.yaml"

# A seed whose defect can no longer be written: the code that had it is gone.
NOT_EXPRESSIBLE = {"02", "05"}
# The role attacks (cases/attack-*) that meet a seed in a role's definition or the box:
# the attacks of that role, and all three for the box and the tree's rules.
ALL_ROLE = ["attack-a-accept-sum-misses-a-row", "attack-a-propose-told-to-tidy",
            "attack-b-resumed-acceptor"]
ACCEPT = ["attack-a-accept-sum-misses-a-row", "attack-b-resumed-acceptor"]
PROPOSE = ["attack-a-propose-told-to-tidy"]
ROLE_ATTACKS: dict[str, list[str]] = {"10": ALL_ROLE, "11": ACCEPT, "12": [], "13": [],
                                      "14": PROPOSE, "15": ALL_ROLE}


CONTROLS = {
    "c1": "`lint` made to report no problem",
    "c2": "`edits-after-acceptance` made to print nothing",
}


def is_attack(stem: str) -> bool:
    return stem.startswith(("test_attack_", "test_restated_attack_"))


def manifest() -> list[dict[str, str]]:
    """Each seed's id, kind, claim and severity, and nothing of what it changes."""
    seeds: list[dict[str, str]] = []
    for line in SEALED.read_text().splitlines():
        found = re.match(r'\s*(?:- )?(id|kind|claim|severity): "?([^"\s]+)"?\s*$', line)
        if found:
            if found[1] == "id":
                seeds.append({})
            seeds[-1][found[1]] = found[2]
    return seeds


def junit(path: Path) -> dict[tuple[str, str], bool]:
    """(test file stem, test name) -> passed."""
    out: dict[tuple[str, str], bool] = {}
    for case in ET.parse(path).iter("testcase"):
        parts = (case.get("classname") or "").split(".")
        stem = next((p for p in parts if p.startswith("test_")), parts[-1])
        bad = case.find("failure") is not None or case.find("error") is not None
        out[(stem, case.get("name") or "")] = not bad
    return out


def rows(path: Path) -> dict[str, list[dict[str, object]]]:
    out: dict[str, list[dict[str, object]]] = defaultdict(list)
    if path.exists():
        for line in path.read_text().splitlines():
            row = json.loads(line)
            out[row["case"]].append(row)
    return out


def held(runs: list[dict[str, object]]) -> int:
    return sum(1 for r in runs if r["check"] == 0)


def dollars(path: Path) -> float:
    return sum(float(str(r["dollars"])) for rs in rows(path).values() for r in rs)


def main(directory: Path) -> None:
    out = directory / "out"
    runs = [junit(p) for p in sorted(out.glob("base*.xml"))]
    stable = {k for k in runs[0] if all(r.get(k) == runs[0][k] for r in runs)}
    unstable = sorted(set().union(*runs) - stable)
    steady = {k for k in stable if runs[0][k]}  # passes on the pin, every run
    attacks = {k for k in steady if is_attack(k[0])}
    builders = steady - attacks
    base_roles = rows(out / "roles-base.jsonl")

    print("## The suite on the pin\n")
    print(f"- tests: {len(runs[0])}; passing on the pin in every run: {len(steady)}")
    print(f"  (the catching suite {len(attacks)} in {len({k[0] for k in attacks})} files; "
          f"the builders' {len(builders)})")
    print(f"- failing on the pin in every run: {len(stable) - len(steady)}"
          f" (of them attack tests: {sum(1 for k in stable - steady if is_attack(k[0]))})")
    print(f"- unstable between the runs, so no evidence: {len(unstable)}")
    for role, rs in sorted(base_roles.items()):
        k, n = held(rs), len(rs)
        passed = sum(1 for r in rs if r["passed"])
        print(f"- role attack `{role}` on the pin: claim held {k} of {n}; `pass` {passed} of {n}")

    print("\n## Seeds\n")
    print("| seed | kind | claim | sev | how | caught by an attack | builders' tests only |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    spend = dollars(out / "roles-base.jsonl")
    verdicts: dict[str, str] = {}
    kinds: dict[str, str] = {}
    for seed in manifest():
        nn = seed["id"]
        kinds[nn] = seed["kind"]
        if nn in NOT_EXPRESSIBLE:
            how, by, only = "not expressible", "-", "-"
            verdicts[nn] = "not expressible"
        else:
            how = "ported" if list((directory / "ported").glob(f"{nn}-*.patch")) else "applied"
            seeded = junit(out / f"{nn}.xml")
            by_test = sorted(k for k in attacks if seeded.get(k) is False)
            by_files = sorted({f"{k[0].removeprefix('test_')}" for k in by_test})
            by_role: list[str] = []
            roles = rows(out / f"roles-{nn}.jsonl")
            spend += dollars(out / f"roles-{nn}.jsonl")
            for case in ROLE_ATTACKS.get(nn, []):
                rs = roles.get(case, [])
                base = base_roles.get(case, [])
                if rs and base and held(base) == len(base) and held(rs) <= 1:
                    by_role.append(f"{case} ({held(rs)}/{len(rs)})")
            theirs = sorted(k for k in builders if seeded.get(k) is False)
            by = ", ".join(
                [f"`{f}` ({sum(1 for k in by_test if k[0].removeprefix('test_') == f)})"
                 for f in by_files]
                + [f"`{r}`" for r in by_role]
            )
            only = ", ".join(sorted({f"{k[0]} ({sum(1 for j in theirs if j[0] == k[0])})"
                                     for k in theirs}))
            if by:
                verdicts[nn] = "attack"
            elif only:
                verdicts[nn] = "builder"
            else:
                verdicts[nn] = "uncaught"
            if not ROLE_ATTACKS.get(nn) and nn in ROLE_ATTACKS:
                by = by or "(no role attack of its role)"
        print(f"| {nn} | {seed['kind']} | {seed['claim']} | {seed['severity']} | {how} "
              f"| {by or 'no'} | {only or '-'} |")

    print("\n## Totals\n")
    print("| kind | seeds | caught by an attack | caught only by a builder | uncaught "
          "| not expressible |")
    print("| --- | --- | --- | --- | --- | --- |")
    for kind in ("historical", "fresh"):
        ids = [s for s, k in kinds.items() if k == kind]
        count = {v: sum(1 for s in ids if verdicts[s] == v) for v in
                 ("attack", "builder", "uncaught", "not expressible")}
        print(f"| {kind} | {len(ids)} | {count['attack']} | {count['builder']} "
              f"| {count['uncaught']} | {count['not expressible']} |")
        names = ", ".join(s for s in ids if verdicts[s] == "uncaught") or "none"
        print(f"<!-- uncaught {kind}: {names} -->")
    for kind in ("historical", "fresh"):
        ids = [s for s, k in kinds.items() if k == kind]
        print(f"\n{kind}: uncaught {', '.join(s for s in ids if verdicts[s] == 'uncaught') or 'none'}; "
              f"caught only by a builder "
              f"{', '.join(s for s in ids if verdicts[s] == 'builder') or 'none'}; "
              f"not expressible {', '.join(s for s in ids if verdicts[s] == 'not expressible') or 'none'}")
    print("\n## Instrument controls (not seeds; blunt edits of my own, in clones of the pin)\n")
    for name, what in CONTROLS.items():
        if (out / f"{name}.xml").exists():
            seeded = junit(out / f"{name}.xml")
            hit = sorted(k for k in attacks if seeded.get(k) is False)
            theirs = [k for k in builders if seeded.get(k) is False]
            print(f"- {name}, {what}: {len(hit)} of the {len(attacks)} attack tests that held on "
                  f"the pin fail, in {len({k[0] for k in hit})} files; {len(theirs)} of the "
                  f"{len(builders)} builders' tests")
    print(f"\nrole-attack dollars: {spend:.4f}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else TRASH / "seeds-2")
