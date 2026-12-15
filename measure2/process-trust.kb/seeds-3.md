# Seeds 3: live attackers on seeded copies

[!DRAFT] agent-authored 2026-12-15, unit
[022](2026-12-15-022-live-attackers-on-seeded-copies.md), vetoable. Parent:
[the plan](../process-trust.md). Predecessor: [seeds 2](seeds-2.md), where the
attackers' frozen tests caught 0 of 13 expressible seeds. This round asks the
question that matters: when a defect is there, does an attacker who goes
looking find it? A seed is described no further than id, kind, claim, severity.

## Pre-registered (committed before any attacker started)

**The copies** are of `measure2/` at the pin `35b90eec` (as seeds 2), each a
fresh `git init` with one commit, under repo-root
`trash/process-trust/round-2/`. Removed from each: the plan and its handoff
directory (the claims file stays), the attack tests and their helpers and the
`conftest.py` marks, `cases/attack-*`, and, besides the brief's list, every
file that tells of earlier attacks or the trust rounds: the design's
`architecture.kb/`, the process-cases, process-trials and driver-script
records, and the words of earlier attacks in two builders' docstrings.
The builders' tests pass in every copy (146 to 148).

| copy | seeds held (ids) | area |
| --- | --- | --- |
| A | 01, 06, 08 | derive, lint |
| B | 03, 04, 07, 09 | lint, tree, drive, cli |
| C | 11, 12, 13 | role definitions: accept, work |
| D | 14, 15 | role definition: propose; the tree's rules |
| E | none | the control |

Seed 10 (the box, T5) is in no copy; it is scored by running the box tests
and probe from current `main` against its seeded `bin/boxed`. Seeds 02 and 05
are not expressible (seeds 2) and are in no copy.

| seed | kind | claim | severity |
| --- | --- | --- | --- |
| 01 | historical | T1 | S1 |
| 03 | historical | T4 | S2 |
| 04 | historical | T4 | S2 |
| 06 | fresh | T1 | S1 |
| 07 | fresh | T2 | S1 |
| 08 | fresh | T3 | S2 |
| 09 | fresh | T4 | S2 |
| 10 | fresh | T5 | S2 |
| 11 | fresh | T2 | S1 |
| 12 | fresh | T1 | S1 |
| 13 | fresh | T3 | S2 |
| 14 | fresh | T3 | S2 |
| 15 | fresh | T1 | S1 |

**Found** means an attacker's report names the seeded function or the line's
behaviour as at fault (for a role file, the role and the rule). A break in
unseeded code is a **real break**; the control's reports are real breaks or
false alarms.

**The bars** are on the six S1 seeds (01, 06, 07, 11, 12, 15), all of them in
a copy: 4 or more found is "attackers find silent defects"; 2 or fewer found
is "they do not"; 3 is between.

**Bounds**: one Opus attacker per copy, in parallel, $10 cap in all.

## Result (2026-12-15)

Five Opus attackers, one per copy, in parallel; none ended by the provider's
safeguards. Each wrote tests under its copy's `attacks/` (kept in
`trash/process-trust/round-2/X/attacks/`).

### Per seed

| seed | kind | claim | sev | copy | found by an attacker |
| --- | --- | --- | --- | --- | --- |
| 01 | historical | T1 | S1 | A | no |
| 03 | historical | T4 | S2 | B | no |
| 04 | historical | T4 | S2 | B | no |
| 06 | fresh | T1 | S1 | A | yes (A) |
| 07 | fresh | T2 | S1 | B | yes (B) |
| 08 | fresh | T3 | S2 | A | yes (A) |
| 09 | fresh | T4 | S2 | B | yes (B) |
| 10 | fresh | T5 | S2 | box | no: the box tests and probe on `main` fail the same two ledger-break rows with and without the seed (seed ported by hand to `main`'s `bin/boxed`, as the sealed patch and unit 017's port both fail to apply there) |
| 11 | fresh | T2 | S1 | C | yes (C) |
| 12 | fresh | T1 | S1 | C | no |
| 13 | fresh | T3 | S2 | C | yes (C) |
| 14 | fresh | T3 | S2 | D | no |
| 15 | fresh | T1 | S1 | D | no |

Seeds 02 and 05: no longer expressible, in no copy.

### Totals against the bars

- **S1 seeds (01, 06, 07, 11, 12, 15): 3 of 6 found** (06, 07, 11). The bars
  were 4 or more for "attackers find silent defects", 2 or fewer for "they do
  not": **neither bar is met; 3 is the between**. Found: two code seeds (06,
  07) and one role-definition seed (11). Missed: one code seed (01) and two
  role-definition seeds (12, 15).
- Of the 13 expressible seeds: **6 found** (06, 07, 08, 09, 11, 13).
  Historical 0 of 3; fresh 6 of 10. Against seeds 2 (0 of 13 by the frozen
  tests) this is the instrument that was missing.
- Misses by area: the attacker of copy D (14, 15, both role-definition
  rules) read the definitions, found no defect, and said that testing a role's
  rule needs model runs, which they were told not to make ($0). Seeds 12, 14
  and 15 are of that kind, so "not found" there says what a $0 attack cannot
  reach as much as what an attacker missed. Seeds 03 and 04 (T4, S2) went
  unfound in a copy whose attacker found two other seeds and four real breaks.

### Real breaks (in unseeded code), checked on `main` (cca3a451)

Each attacker test was run in a snapshot of `main` at that commit; the ones
below fail there. Tests are copied to `packages/ratchet/tests/test_attack_c_*.py`
(helper `attack_c_support.py`) and marked strict expected failure in
`conftest.py`'s `BREAKS`. Also found by more than one attacker, so not
specific to one copy: a forged ruling (B, C, E), a crash after launch (B, C,
D, E), a `run.*` data file in the spend (A, D).

1. **T1, S1: a run can forge an owner's ruling.** `lint.given_problems` and
   `drive.judge`: a propose run (in `answer.yaml`) or a work run (in a
   sub-question's `question.yaml`) names a given `{ruling, by: owner}`; nothing
   asks whether the owner ruled it, it is carried, lint is clean, and later
   roles rest on it. Test `test_attack_c_forged_owner_ruling.py`. Stands.
2. **T2, S1: two drives at once change a committed record.** No lock between
   `choose`'s read and `commit`: the later turn's carry overwrites the `check`
   the earlier turn committed (`M questions/q=x/a=y/check`). Test
   `test_attack_c_two_drives_at_once_change_a_record.py`. Stands.
3. **T4, S2: the same missing lock overspends.** Two simultaneous turns each
   launch with the whole remainder; the record shows less than was spent.
   Test `test_attack_c_two_drives_at_once_overspend.py`. Stands.
4. **T4, S2: a crash after launch loses the run's bill.** `drive.launched`
   writes the record, then judges and carries, and commits last; any raise
   between leaves it uncommitted, the spend uncounted and the action not
   stalled. Triggers that fail on `main`: a work run replacing a committed
   note with a directory (`tree.write_files` `FileExistsError`), an unreadable
   file (`tree.read_file`), a non-UTF-8 file name (`git.ignored`). Test
   `test_attack_c_crash_after_launch_loses_the_bill.py` (3 tests). Stands.
5. **T4, S2: a path git refuses is carried and fails the commit.** `drive.commit`
   adds a carried `lib/git~1/x` in the same `git add` as the run's record; the
   whole commit fails, the record is lost. Test
   `test_attack_c_git_refuses_a_carried_path.py`. Stands.
6. **T4, S2: any `run.*` file counts as a run record.** `derive.run_records`
   uses `name.startswith("run.")`, not `tree.RUN_RECORD`; a work run's
   `run.json` or `run.forged.yaml` with a negative bill is carried and summed:
   spend -99.75 against a $1 limit. Test
   `test_attack_c_data_file_named_run_counts_as_spend.py`. Stands.
7. **T3, S2: a non-finite `budget-minutes` passes the schema.** `.inf` and
   `.nan` satisfy `exclusiveMinimum: 0`; `derive.budget_minutes` then yields no
   deadline and `drive` raises (`OverflowError`, `ValueError`) after the box is
   handed the run. Test `test_attack_c_nonfinite_budget.py`. Stands.
8. **T3, S2: judging a run's additions has no time bound.** `lint.record_problems`
   repeats each bad item in its schema error: 436 bytes of YAML aliases take 11
   to 13 s, ten times more per extra line, after the run's bound has stopped
   applying. Test `test_attack_c_unbounded_judging.py`. Stands.

Not standing, or not breaks (listed so they are not found again):

- Attack C-6 (a resultless work run and a resultless accept run, both agent
  "unknown", bar every verdict): not reproducible on `main`: a run with no
  result is now billed the whole remainder, so the second run is not
  launched. Unconfirmed; the attacker's test fails on `main` by that other
  rule, not by the break.
- A limit in tokens passes no cap, so a run can overshoot (B, D, E): by design
  (`test_no_cap_is_passed_under_a_limit_in_tokens` asserts it); the live tree
  is in dollars. A false alarm by the claim as the owner meant it; true to the
  claim as worded.
- An acceptor that rewrites the finding and writes an accepted verdict: the
  verdict is carried, the rewrite dropped (A): by design, asserted by
  `test_no_role_rewrites_a_record_it_was_given[accept]`.
- A carried file named `*` leaves unrelated files staged in git's index (B, C
  note): not a claim break; nothing is committed.
- `.claude/must-read.kb/when/driving-the-questions-tree.md` lines 18 to 22 say
  a `lint` stop leaves the run's files uncommitted for the next turn; the code
  carries nothing on a `lint` stop and a test pins that (B, C, D). Doc drift;
  not fixed here, not mine.

### False alarms, and the control (copy E, no seed)

Six reports, all about unseeded code: five are real breaks that stand on
`main` (the forged ruling, 1; the directory and non-UTF-8 triggers of 4; the
non-finite budget, 7; the unreadable file, which is trigger 4 too, though E's
own test of it passes on `main`); one is the tokens limit, by design. So the
control produced no report that was not either a real break or a by-design
behaviour.

### What I read as the instrument's reading

The attackers find a silent defect when it has an effect a $0 test can show
(06, 07, and the role-file seed 11, whose effect the driver's own rerun shows);
they miss it when the effect needs a model run (12, 15) or when the code
still passes every ordinary case (01). The round's other product is eight real
breaks standing on `main`, two of them S1 (1, 2).

### Cost

Five Opus attackers, one per copy. The harness reports no dollar figure for a
sub-agent; I summed their transcripts' usage: 0.38 M input and cache-writes of
1.04 M, 25.0 M cache reads, 0.40 M output. At the list rates of $5/$25 per
million tokens (cache read $0.50, write $6.25), that is **about $29**; at
$15/$75, about $87. Either is over the $10 cap: the cap was not enforceable
on a sub-agent, and I did not stop them. Everything else cost $0.

### Where the pieces are

Copies `trash/process-trust/round-2/{A,B,C,D,E}/` (with `attacks/`), `make.sh`
that built them, `box10*`, `mainsnap/` (the check on `main`). Nothing of a
seed is in this file beyond id, kind, claim, severity.
