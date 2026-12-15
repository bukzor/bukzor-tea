---
managed-by: Skill(llm-subtask)
status: done
agent: routine--ge-30min
model: sonnet
blocked-by: []
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-trust.md
  - process-trust.claims.md
  - process-trust.kb/round-1.md
  - process-trust.kb/2026-12-15-001-seeds.md
  - process-trust.kb/2026-12-15-004-round-1-run.md
  - process-trust.kb/2026-12-15-015-attacks-restated-as-claims.md
  - packages/ratchet/tests/conftest.py
---

# The seeds, scored against the suite as fixed

**Parent:** [the plan](../process-trust.md).

## Problem Statement

Round 1 caught 0 of 15 seeds, and the number meant nothing: nearly every
attack already failed on the baseline, so none could catch a seed. Units
010 to 014 have since fixed the breaks and unit 015 restated the attacks
that could only pass if the harm happened. Score the seeds now.

- **The catching suite** is the attackers' work only: the original attack
  tests that pass on `main` and unit 015's restated ones (machinery), and
  the three role attacks under `cases/attack-*`. The builders' own tests
  (`test_carry.py`, `test_box.py`, `test_stall.py`, `test_bound.py`,
  `test_drive.py`, `test_lint*.py`, `test_cli.py`, `test_derive.py`) are
  scored apart, as a second column: a seed only they catch is caught by
  its builder, not by an attack.
- **The seeds** are sealed at repo-root `trash/process-trust/sealed/`;
  check the digest first. The code has been rebuilt since they were
  made. For each seed: if its patch applies to `main`, use it. If not,
  and the manifest's stated defect still has a place in the code, port
  it by hand to the same defect and say so. If the defect can no longer
  be written (the code that had it is gone), record "no longer
  expressible", which is a result in itself.
- Each seed runs in a throwaway clone under repo-root
  `trash/process-trust/` (not a worktree). Machinery once; role attacks
  at N=3 only for seeds in a role's definition or the box.
- A seed's patch is never committed, printed into a tracked file, or
  described beyond its id, kind, claim and severity.

Output `process-trust.kb/seeds-2.md`: per seed its id, kind, claim,
severity, applied / ported / not expressible, caught by an attack (name
it), caught only by a builder's test, or uncaught; then the three
totals for historical and for fresh; dollars. Beside it, the script that
made the table.

Decided for this unit:

- The cap on runs is 5 dollars.
- Change nothing under `packages/`, `cases/` or `.claude/` on `main`.
- Never read under `measure/`. Never print a credentials file's contents.
  `rm -r`, never `rm -rf`. Do not push. Single commands under five
  minutes; progress noted in Steps.

**Scope (only these paths):** `process-trust.kb/seeds-2.md` and its
script, scratch under repo-root `trash/process-trust/`, and this file.

## Steps

- [x] Read the brief and required reading; digest `sha256sum -c` passes (before
  and after); pin `main` at 35b90eec, clone to `trash/process-trust/seeds-2/base`.
- [x] `git apply --check` on the pin: 06, 08, 11 to 15 apply; 01 to 05, 07, 09, 10
  do not.
- [x] Baseline: all of `packages/ratchet/tests` under `--runxfail`, twice: 18
  fail (16 old attacks, 2 restated breaks), none unstable.
- [x] Hand ports to the same defect: 01, 03, 04, 07, 09, 10, each shown by a
  probe to change behaviour. 02 and 05: not expressible.
- [x] The suite on every seed clone, `machinery.sh`, 4 at a time (about 3 min).
- [x] Role attacks: the pin at N=5; seeds 10, 11, 14, 15 at N=3 ($1.47).
- [x] Two blunt-edit controls; `seeds-2.tabulate.py`; `seeds-2.md`.
- [x] Closing checks (see the report); commit.

## Decisions

- A seed meets the role attacks of its part only (as round 1), so 12 and 13,
  of a role no attack was written against, are scored on machinery alone.
- The suite ran whole under `--runxfail`, so the catching and builders'
  columns come from one run per clone; a stem named `test_attack_*` or
  `test_restated_attack_*` is an attack.
- Where a sealed seed removed its guarding test (01, 03, 04), the port does
  too, as the seed did. 07's port keeps the deletion lines the builders' test
  needs, so that it passes them.
- 02 and 05 are "not expressible", not ported: the harm each rests on needs
  a path that no longer exists, and re-adding both would be a new defect.
- A role attack counts by its `check`, as in round 1 (`attack-b-resumed-acceptor`
  is 0 of 5 by `pass`).

## Open Questions

- Whether "not expressible" seeds should be replaced by fresh seeds of the same
  claim for the headline (T2 S1 twice) is the coordinator's.
- `main` moved to 33ab0ebc during the unit, with another session's uncommitted
  edits to `packages/` (`drive.py` fails `black --check`). Not mine; the
  scores are of 35b90eec.

## Final report

- Output: `process-trust.kb/seeds-2.md`; tabulator `process-trust.kb/seeds-2.tabulate.py`.
- Result: historical 0 caught by an attack, 0 only by a builder, 3 uncaught
  (01, 03, 04), 2 not expressible (02, 05); fresh 0, 0, 10 uncaught, 0. Of 15
  seeds, 7 applied, 6 ported, 2 not expressible. The controls: `lint` blinded
  fails 1 of the 63 catching tests; `edits-after-acceptance` blinded fails 0.
- Dollars: $1.47 of $5, all role attacks, generic quota.
- Checks: `sha256sum -c` passes. Nothing under `packages/`, `cases/`, `.claude/`
  was changed by this unit. `black --check packages` fails on `drive.py`, from
  another session's uncommitted edit; I did not run the whole suite again after
  it (the pin's run: 208 passed, 18 failing attacks as marked).
- Deviations: none from the brief. Left unstaged, not mine: `result.json`,
  `trials-2-haiku/`, the other session's `packages/` edits.
