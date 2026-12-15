---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
