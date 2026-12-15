---
label: CARRY_IN_PLACE
standing: agent
verdict: rejected
why:
  - carry-from-a-copy.md
---

# The driver checks the run's diff in the working tree, and undoes the rest

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `carry-from-a-copy.md`.

The answer: the run writes in the working tree as now; before the
commit, the driver reads `git status` under the run's directory,
restores what was changed or removed, deletes what its role may not
add, and commits the rest.

Declined for three reasons:

- `git status` does not show what git ignores, so
  `attack_b_ignored_check_input` and `attack_b_ignored_run_records`
  need rules of their own.
- The driver would delete and restore files in the owner's working
  tree, where a fault in that code damages work no commit holds.
- The working tree stays the record, so a writer outside every turn,
  such as `attack_a_check_runs_unboxed`, still reaches the state.
