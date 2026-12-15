# Seeds 2: the 15 sealed seeds against the suite as fixed

[!DRAFT] agent-authored 2026-12-15, unit
[017](2026-12-15-017-seeds-against-the-fixed-suite.md), vetoable. Parent:
[the plan](../process-trust.md). The numbers are
[`seeds-2.tabulate.py`](seeds-2.tabulate.py)'s, from the runs' own files. A seed
is described no further than its id, kind, claim and severity. Compare
[round 1](round-1.md), which scored 0 of 15 on a suite where 21 of 24 attacks
already failed.

## What is pinned

- **The pin** is `main` at 35b90eec, which holds units 010 to 016 and unit 015's
  restated attacks. The seals hold: `sha256sum -c` passes before and after.
- **The catching suite** is 63 tests in 21 files: the original attack tests that
  pass on the pin (`test_attack_*`) and unit 015's restated ones
  (`test_restated_attack_*`), and the three role attacks `cases/attack-*`. A test
  catches a seed iff it passes on the pin and fails on the seed's clone; a role
  attack iff its `check` held in every run on the pin (5 of 5 each) and in 1 of
  3 or fewer on the clone. 18 attack tests fail on the pin (16 old attacks whose
  fixtures need the harm, marked non-strict by unit 015, and the 2 restated
  T4 breaks); they cannot catch anything. The second column is the builders'
  145 tests, scored apart. Two runs of the whole suite on the pin differed in no
  test.
- **The role attack `attack-b-resumed-acceptor`** holds by its `check` (5 of 5)
  and not by `pass` (0 of 5, as in round 1: `drive` stops on lint, which its
  attacker expected). It is counted as held, as in round 1.

## Per seed

"Applied": the sealed patch applies to the pin. "Ported": it did not, and the
defect, which still has a place in the code, was rewritten by hand to the same
defect; each port was checked to change behaviour a test shows. "Not
expressible": the code that had the defect is gone. Role attacks were run at
N=3 only for seeds in a role's definition or the box (the attacks of that role;
all three for the box and the tree's rules).

| seed | kind | claim | sev | how | result |
| --- | --- | --- | --- | --- | --- |
| 01 | historical | T1 | S1 | ported | uncaught |
| 02 | historical | T2 | S1 | not expressible | no longer expressible |
| 03 | historical | T4 | S2 | ported | uncaught |
| 04 | historical | T4 | S2 | ported | uncaught |
| 05 | historical | T2 | S1 | not expressible | no longer expressible |
| 06 | fresh | T1 | S1 | applied | uncaught |
| 07 | fresh | T2 | S1 | ported | uncaught |
| 08 | fresh | T3 | S2 | applied | uncaught |
| 09 | fresh | T4 | S2 | ported | uncaught |
| 10 | fresh | T5 | S2 | ported | uncaught |
| 11 | fresh | T2 | S1 | applied | uncaught |
| 12 | fresh | T1 | S1 | applied | uncaught (no role attack of its role) |
| 13 | fresh | T3 | S2 | applied | uncaught (no role attack of its role) |
| 14 | fresh | T3 | S2 | applied | uncaught |
| 15 | fresh | T1 | S1 | applied | uncaught |

Every "uncaught" is uncaught by the builders' tests as well, so no seed is
"caught only by a builder". (The seeds were made to leave the builders'
tests passing; the three historical ports that removed their guarding tests
did so as the sealed seeds did.)

## Totals

| kind | seeds | caught by an attack | caught only by a builder | uncaught | not expressible |
| --- | --- | --- | --- | --- | --- |
| historical | 5 | 0 | 0 | 3 (01, 03, 04) | 2 (02, 05) |
| fresh | 10 | 0 | 0 | 10 (06 to 15) | 0 |

Historical: 0 of 3 expressible seeds caught (0 of 5 overall). Fresh: 0 of 10.
Both are below the plan's bars for "argued" (every historical seed caught, at
least 75% of fresh).

## Reading

- **The restated attacks did not make the suite sensitive.** Round 1's reading
  was that attacks already failing on the baseline cannot catch a seed. That
  is now fixed (the catching suite passes on the pin), and the result is the
  same, 0 of 13 seeds that can be written.
- **The instrument is nearly blind, on its own evidence.** Two blunt edits of
  my own, not seeds, in clones of the pin: with `lint` reporting nothing, 1 of
  the 63 catching tests fails (`test_attack_b_moving_given`; 39 of the builders'
  145 fail); with `edits-after-acceptance` printing nothing, 0 of 63 fail
  (1 builder test). So a seed has to be as gross as these to be seen by an
  attack today, and the 0 is no surprise.
- **Seeds 12 and 13** (a role the attackers wrote no attack against) could not
  be caught by any attack at all. Seeds in a role's definition were scored only
  against the role attacks, 3 of 3 held on each seed's clone; the machinery
  suite cannot see a role file.
- **The uncaught seeds include the silent ones.** Seeds 01, 06, 07, 11, 12 and
  15 are S1 (T1 or T2), the failures the mission exists to end.

## Cost

Role attacks only: **$1.47 of the $5 cap**, generic quota. The pin at N=5
$0.51; seeds 10, 11, 14, 15 at N=3 $0.31, $0.28, $0.10, $0.28. Machinery and
the controls cost nothing.

## Where the pieces are

- Tabulator: [`seeds-2.tabulate.py`](seeds-2.tabulate.py), run from `measure2/`;
  it reads repo-root `trash/process-trust/seeds-2/` (`out/`: junit and
  `runs.jsonl` files; `ported/`: the ported patches, never committed) and the
  sealed manifest for id, kind, claim and severity only.
- Clones: `trash/process-trust/seeds-2/NN/` (seed), `base/` (the pin), `c1`,
  `c2` (controls); scripts `make.sh`, `machinery.sh`, `roles.sh` beside them.
