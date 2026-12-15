---
label: STALL_AFTER_TWO
standing: agent
todo: true
why:
  - ../../requirements.kb/bounded-work.md
  - ../../requirements.kb/state-is-derived.md
  - ../what-writes-the-tree/carry-from-a-copy.md
---

# An action is stalled when its last two runs saw the node as it is now

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. The held answer to `../when-a-node-stalls.md`.

Each run record holds what the run saw: a digest of its node as
committed, run records aside. An action is stalled when the last two
runs of its role on that node saw the node as it is now, which means
neither carried anything. `next` does not offer a stalled action, so
the driver works everything else, and its `nothing-ready` stop lists
the stalled actions once, when the pass has nothing left. Any addition
to the node, such as the owner's note or a new answer, changes what the
next run would see, and so releases it. The stall is derived from the
records, with no state kept apart from them.

A run that ends in error is one more run that left nothing, not a stop.
Its record keeps the error, and the second such run stalls the action.

## The cause

Only the records a run adds tell the driver a run did something, and
nothing compared one turn with the last. A run that left nothing looked
like progress, and a run that failed looked like a cause for the owner.

## The attacks it closes

- T3 and T4: both of `attack_a_empty_run_is_relaunched` (propose and
  work), and `attack_b_no_known_end`.
- Known break K10's second half: a transient API error gets one fresh
  retry, and reaches the owner only if it repeats.
- It also bounds the loops the other changes could start: a run whose
  additions are all dropped, and a run killed at its bound.

## What it deletes or makes unneeded

The `run-failed` stop, which becomes a line in the run's record.

## What it costs

- Owner's time: about 2 minutes now. Later, one look per stalled action,
  at the end of a pass, which is the real cause it names.
- Fable: none.
- Generic quota: a build unit of about $2. Per stall, two runs of about
  $0.1 each.
