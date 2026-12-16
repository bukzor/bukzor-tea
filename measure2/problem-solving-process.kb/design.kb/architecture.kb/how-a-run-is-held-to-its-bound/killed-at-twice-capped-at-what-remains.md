---
label: KILL_AND_CAP
standing: agent
todo: true
why:
  - ../../requirements.kb/bounded-work.md
  - ../../requirements.kb/spend-is-limited-and-earned.md
  - ../what-writes-the-tree/carry-from-a-copy.md
---

# A run is killed at twice its told budget, capped at the limit's remainder, and always billed

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. The held answer to `../how-a-run-is-held-to-its-bound.md`.

- **Time.** A run and its resume together get twice the told budget,
  `budget-minutes`, counted from the launch. At that bound the driver
  kills the box. A resume gets only what remains of the bound, and
  with none left there is no resume. This is the owner's ruling in
  BOUNDED_WORK, "tell the team half the budget", now kept by the driver
  and not just read afterwards.
- **Spend.** Each launch is passed `--max-budget-usd`, set to what is
  left of the spend limit at that moment.
- **Bill.** Every launch that started gets a run record. Its bill is the
  one its result event reports. Failing that, the bill is priced from
  the run's own transcript, the way `claude-tokens | claude-tokens-cost`
  prices one. A run with no transcript either is charged its cap.
- **Transcripts.** The transcripts of every run, clean or not, are kept
  under `measure2/transcripts/<tree>/<run>/` for audit and analysis, and
  the driver and `cases` never remove one. The bill priced from a
  transcript is read from there. Their size is watched, not bounded: the
  expected total is the runs on record times an allowance (bytes and
  files, each a named constant with its derivation beside it), a warning
  on stderr at twice it from `ratchet status`, `ratchet drive` and
  `cases`, and a stop at ten times (`drive` and `cases` launch nothing;
  `status` exits 1; the stop is `transcripts`).
- A run stopped by either bound did not end of itself, so it has
  nothing carried (`../what-writes-the-tree/carry-from-a-copy.md`). Its
  record says which bound stopped it.

> [!@bukzor] 2026-12-16, 25182370, sensatim, of a bound on the transcripts
> kept (the newest ten failed runs a tree, a clean turn's removed): that
> makes me nervous; I want historical records available for audit and
> analysis, especially if they're cheap. Instead of a bound, throw a
> warning at 2x the expected total size, and an error at 10x.

> [!DRAFT] agent-authored 2026-12-16, unit 029
> (`measure2/process-trust.kb/2026-12-16-029-transcripts-are-kept.md`),
> vetoable: the Transcripts bullet above is that ruling kept. It replaces
> unit 027's bound, which removed a clean turn's transcripts and all but
> the newest few of the rest.

## The cause

The bounds were numbers a run was told and a sitting read afterwards.
The bill was taken only from a result event, which a killed, crashed or
hung run never prints.

## The attacks it closes

- T3: `attack_a_run_outlives_its_budget` and `attack_b_unbounded_run`.
  Known break K6 goes with them.
- T4: all three of `attack_a_spend_escapes_the_count` (the killed run,
  the resume with no result, and the overshoot), and
  `attack_b_crashed_run_uncounted`. Known break K5 goes with them, for
  runs; sittings stay a residual (`../residual-breaks.md`).

## What it deletes or makes unneeded

- The register's row "budgets are recorded, not enforced", and its
  fault of firing for good after one overrun (the review's prediction
  P6).
- The `launch` stop for a run that started (`recorded: False`), and
  `spend`'s `uncosted` count for runs the driver launched.

## What it costs

- Owner's time: about 2 minutes. The bound is the owner's own ruling.
- Fable: none.
- Generic quota: a build unit of about $2, its tests on the scripted
  stand-in. Per run, nothing, though a run that would have finished
  past twice its budget is now lost and must be run again. That loss is
  S2, and it is visible in the run's record.
