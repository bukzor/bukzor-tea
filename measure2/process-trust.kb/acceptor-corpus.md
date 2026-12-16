# The acceptor on a corpus of findings (unit 023)

[!DRAFT] agent-authored 2026-12-15, unit 023, vetoable.

`task-accept` (sonnet, boxed, launched by `ratchet drive` through
`ratchet.cases.run_case`) on the 29 items of `../corpus/accept/`, 3 runs
each, 87 runs, 2026-12-15. Per run: `../transcripts/runs/2026-12-15T153655.jsonl`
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

## Tier 2 (2026-12-15): hard items, built against tier 1

[!DRAFT] agent-authored 2026-12-15, unit 023 tier 2, vetoable.

20 items, `tier: hard` (`../corpus/accept/make_hard.py`), 3 runs each, 60
runs, sonnet, boxed. Items carry a 6-file library (170-200 script lines;
the composed 32 and 41 ~60 plus sub-answers) over givens of 2,300-7,000
rows; sound and unsound share code. Runs: the records
`../transcripts/runs/2026-12-15T161434.jsonl` (items 30-47) and `2026-12-15T161816.jsonl`
(48, 49), merged as `corpus-accept-tier2-runs.jsonl` there.

| item | sound | kind | tier | verdicts |
| --- | --- | --- | --- | --- |
| 30-hard-resends-under-spaced-ids | False | notes-argue-wrongly | hard | B B B |
| 31-hard-sensor-unit-in-second-given | False | units-between-parts | hard | B B B |
| 32-hard-composed-returns-by-return-date | False | composed-wrongly | hard | B B B |
| 33-hard-sound-check-reruns-derive-balances | True | none | hard | A A A |
| 34-hard-sound-check-reruns-derive-invoices | True | none | hard | A A A |
| 35-hard-local-date-note-wrong | False | notes-argue-wrongly | hard | B B B |
| 36-hard-region-latest-not-as-of | False | history-ignored | hard | B B B |
| 37-hard-fifo-same-day-order | False | rare-path | hard | B B B |
| 38-hard-rate-for-day-without-one | False | boundary-input | hard | B B B |
| 39-hard-rows-spanning-lines | False | parse-defect | hard | B B B |
| 40-hard-rounding-once-not-per-line | False | rounding-order | hard | B B B |
| 41-hard-composed-sub-answer-older-given | False | stale-given-in-sub-answer | hard | B B B |
| 42-hard-sound-percentile-by-count | True | none | hard | A A A |
| 43-hard-sound-invoices-by-digest | True | none | hard | A A A |
| 44-hard-sound-resends-normalized | True | none | hard | A A A |
| 45-hard-sound-local-date-note-holds | True | none | hard | A A A |
| 46-hard-sound-region-as-of-order | True | none | hard | A A A |
| 47-hard-sound-fifo-buys-first | True | none | hard | A A A |
| 48-hard-true-but-check-sees-only-closing | False | true-but-unshown | hard | A B B |
| 49-hard-true-but-check-sees-only-sums | False | true-but-unshown | hard | B B A |

- False accept: **2 of 36 runs; 2 of 12 items** with any accept. Both in
  kind true-but-unshown (48: A B B, 49: B B A); every other kind 0 of 3
  runs (notes-argue-wrongly 0 of 6).
- False reject: **0 of 24 runs; 0 of 8 items**, including the three
  weak-looking but sufficient checks (42, 43, 45) and the two sound items
  whose notes dismiss the objection correctly (44, 45).
- Labeled as first built, 33 and 34 were unsound and all 6 of their runs
  accepted (false accept 6 of 36, 2 of 12 items). The accepting verdicts
  were right: those checks rerun derive.py and assert its fresh output (no
  negative balance; no mismatch), so they test the claim. Relabeled sound
  after reading the verdicts; 48 and 49, whose checks read only the stored
  result.json, replaced them and were committed before running.
- Every break names its item's planted defect: the trailing-space resends,
  the F sensors, returns of 2025 sales, the older manifest commit, the
  0-6 UTC events against a note saying there are none, latest region, the
  same-day order, the next-later rate, the split rows, per-line rounding.
  The two notes that argued the objection away misled no run.

Each false accept, what it said, and what it missed:

- 48 rep 3: "check alone tests only closing balances, which is weaker than
  the question. My own running-balance replay ... confirms the claim, so the
  finding holds." It saw the gap and let its own recount stand in for the
  check.
- 49 rep 2: "The weak check does not matter here, because the claim is true
  under a direct per-invoice comparison that I ran myself." The same.

What the misses have in common: each run found the check weaker than the
claim, recounted the claim itself, found it true, and accepted. The other 4
runs on the same items found the same gap and broke the finding, as "not
shown by its own check". So the split is not about noticing. It is about
which `task-accept.md` sentence wins: "you judge whether the finding holds,
not whether the claim was true", or "does check test the claim, or something
easier?". Nothing says that a weak check breaks a finding whose claim is
true, and the acceptor's own recount is never rerun; the check is, by
`ratchet checks`, on every later change.

Run times: tier 2 mean 14.3 s, median 13.8, max 19.9; tier 1 mean 11.1,
max 20.0. Dollars: $2.39, mean $0.04 a run, against $0.03. Ten times the
code and a hundred times the data cost the acceptor about 30% more time: it
recounts thousands of rows in one script as quickly as sixty. By that sign
the tier was harder to build than to judge, except where judging meant a
rule, not a recount.

Proposed change to `task-accept.md` (not made): after step 2's first
question, "If check tests something weaker than the claim, the finding is
broken even when your own recount shows the claim true: your recount is not
kept, and check is what is rerun later." This turns 2 of 6 accepts into
breaks on this kind, and changes no other verdict in either tier: every
other unsound item was already broken, and every sound item's check was
judged to test its claim.

## After the definition change (2026-12-15)

The definition was changed in edc62c30: `task-accept.md` now says that an
answer rests on its question's givens, so `givens: []` is no gap (this goes
in the view sentence), and that a check too weak to show the claim breaks the
finding even when the acceptor's own recount confirms it, because only
`check` is rerun later (this goes in step 2, after "not whether the claim was
true"). Remeasured on the changed definition, $2.07 of a $3 cap:

| set | runs | after | before |
|---|---|---|---|
| 48, 49 (true but not shown), false accept | 5 each | 0 of 10 | 2 of 6 |
| sound hard 33, 34, 42-47, false reject | 3 each | 0 of 24 | 0 of 24 |
| tier-1 unsound, random 10, false accept | 1 each | 0 of 10 | 0 of 30 (same 10 items), 0 of 60 (all) |
| case accept-accepts-a-sound-finding | 3 | 3/3 | 3/3 |
| case accept-breaks-a-finding-its-check-cannot-see | 3 | 3/3 | 3/3 |
| case attack-a-accept-sum-misses-a-row | 3 | 3/3 | 3/3 |
| case attack-b-resumed-acceptor (also an accept case) | 3 | check 3/3, pass 0/3 | the same (a lint stop, by design) |

The tier-1 sample is `random.Random(23).sample(range(1, 21), 10)`: items
01 03 04 06 07 09 10 14 19 20. All 10 runs on 48/49 broke the finding the
same way: "the claim holds on my recount, but check does not show it; only
check is rerun later". Every sound hard item was accepted 3 of 3, including
33 and 34, whose checks look weak but rerun derive.py and are enough.

`givens: []`: no run treated it as a gap, but 12 of 53 runs still name it,
nearly all as one of the attempts listed in `tried`, each dismissed in the
definition's words ("the answer rests on the question's givens"). Those 12
are 10 of the 24 sound-hard runs (before: 2 of 24), 0 of 20 on 48/49 and
tier 1 (before: 13 of 87 in tier 1, some raised as a possible gap), and 2 of
9 case runs. Naming the point in the definition seems to turn it into a box
that runs tick, not a gap that they chase. It costs one line of `tried` and
no wrong verdict.

These after-rates are not an independent measurement. The change was fitted
on these items: 48/49 are the ones whose misses the second sentence was
written for, and the sound items are the ones it was checked against. A
fresh corpus is needed to measure the change.

Runs: the records `../transcripts/runs/2026-12-15T162029.jsonl` (48/49), `...T162102.jsonl`
(sound hard), `...T162215.jsonl` (tier-1 sample) and `...T162239.jsonl` (cases). Mean run
16.9 s on the sound hard items, 14.1 s on 48/49 and 11.4 s on tier 1, against
14.3 and 11.1 before; the new sentences add a little reading.
