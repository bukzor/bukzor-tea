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
