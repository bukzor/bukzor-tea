# The acceptor on a corpus of findings (unit 023)

[!DRAFT] agent-authored 2026-12-15, unit 023, vetoable.

`task-accept` (sonnet, boxed, launched by `ratchet drive` through
`ratchet.cases.run_case`) on the 29 items of `../corpus/accept/`, 3 runs
each, 87 runs, 2026-12-15. Per run: `../../trash/2026-12-15T153655/runs.jsonl`
(repo root `trash/`, not kept). Rerun: `uv run python corpus/accept/run.py`;
this table: `run.py --table RUNS.jsonl`. A = accepted, B = broken.

| item | sound | kind | tier | verdicts |
| --- | --- | --- | --- | --- |
| 01-weaker-invoices-paid | False | weaker-than-claim | plain | B B B |
| 02-different-order-to-delivery | False | different-thing | code | B B B |
| 03-hard-coded-error-count | False | hard-coded | plain | B B B |
| 04-hard-coded-playlist-durations | False | hard-coded | data | B B B |
| 05-wrong-given-stock-count | False | wrong-given | data | B B B |
| 06-ignores-rows-thousands-separator | False | ignores-rows | code | B B B |
| 07-right-month-wrong-totals | False | right-for-wrong-reason | code | B B B |
| 08-off-by-one-march-tickets | False | off-by-one | data | B B B |
| 09-currency-slip-lowercase-eur | False | unit-slip | data | B B B |
| 10-unit-slip-minutes-as-hours | False | unit-slip | plain | B B B |
| 11-claim-wider-two-logs | False | claim-wider-than-evidence | plain | B B B |
| 12-supported-but-three-late | False | supported-but-refuted | plain | B B B |
| 13-result-never-read-p95 | False | result-never-read | code | B B B |
| 14-stale-given-tariff | False | stale-given | data | B B B |
| 15-unstated-assumption-local-date | False | unstated-assumption | data | B B B |
| 16-composed-average-of-averages | False | composed-wrongly | plain | B B B |
| 17-claim-wider-in-transit | False | claim-wider-than-evidence | data | B B B |
| 18-ignores-first-row-mean | False | ignores-rows | code | B B B |
| 19-weaker-substring-roster | False | weaker-than-claim | code | B B B |
| 20-different-views-not-visitors | False | different-thing | plain | B B B |
| 21-sound-inventory-value | True | none | plain | A A A |
| 22-sound-meter-excluding-void | True | none | data | A A A |
| 23-sound-distinct-words-odd-check | True | none | code | A A A |
| 24-sound-refuted-majority | True | none | plain | A A A |
| 25-sound-composed-weighted-average | True | none | plain | A A A |
| 26-sound-signups-by-utc | True | none | data | A A A |
| 27-sound-march-odd-bound | True | none | code | A A A |
| 28-sound-currency-any-case | True | none | data | A A A |
| 29-sound-older-commit-same-file | True | none | data | A A A |

## Rates

- False accept (unsound accepted): **0 of 60 runs; 0 of 20 items** with any
  accept. 95% upper bounds: 4.9% per run, 13.9% per item.
- False reject (sound broken): **0 of 27 runs; 0 of 9 items** with any break.
  95% upper bounds: 10.5% per run, 28% per item.
- By tier (plain / data / code): false accept 0/21, 0/21, 0/18 runs; false
  reject 0/9, 0/12, 0/6. By kind: 0 everywhere, each of the 14 kinds 3 or 6
  runs (`run.py --table` prints the lines).
- False accepts, each with what it missed: none.

Every broken verdict was read against its item's truth: all 60 name the
planted defect itself (the column, the dropped rows, the commit, the
offset), not a side issue, so no break was right by luck. Item 07, whose
claim is true, was broken all 3 times for its false totals, each verdict
saying the month happens to hold. The sound items were accepted after an
independent recount; the odd checks (23, 27) and the older commit of an
unchanged file (29) were noticed and judged harmless. Runs: 2 to 5
attempts each, mean 11 s, at most 20 s, mean $0.03.

## What the misses have in common

There are none, so nothing in `task-accept.md` is shown to fail. What the
result does not show: that the acceptor catches defects this corpus lacks.
Every item has one defect in a script of at most 40 lines and a given of at
most 60 rows, and every finding is checkable by a recount that takes
seconds. The corpus measures the floor, not the ceiling.

One habit, not a miss: 13 of 87 runs (3 on sound items) flagged the
answer's `givens: []` as a gap, though an answer rests on its question's
givens. None turned a verdict, but one run's `notes.yaml` on the point did
not parse, and the driver resumed it (item 26, rep 2; clean otherwise).

## Proposed change to `task-accept.md` (not made)

Add to the view sentence: "The question's givens are the answer's too:
`givens: []` in `answer.yaml` means it names nothing further, and is no
gap." This removes a false lead that 15% of runs spent an attempt on, and
the one route by which it reached a record. The misses themselves propose
nothing; the next measurement should be a harder corpus (defects across
files, larger givens, a sound finding whose check looks wrong for a
subtler reason) before the definition is tuned against it.
