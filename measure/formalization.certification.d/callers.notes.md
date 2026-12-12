# Unseen callers of the 65 judged pairs, counted blind by the frozen rule
By `callers.rule.md` as frozen at d5b0906, by two counters, on copies renumbered and their sides renamed x and y (`key.tsv` below), the premise read from `premise.md` where stated and from what the code declares elsewhere. They agree on every pair but 27 (`cut/good-customer-and-its-address`), which one counts 1 on each side and the other 0. `callers.tsv` and `callers.2.tsv` hold them rejoined to the pairs' names. The trial before the freeze, on the 22 of stated premise, is at da0d38e.

## Counter 1

# Unseen-callers count, out-1

Applications (premise.md says the module is the whole codebase), 0 on both
sides: 07, 10, 24, 30, 37, 47, 49, 55, 59. No pair declares an entry point,
so every other pair is a library.

### Nonzero counts

- 02 y: `postage` the only public part; jobs rate (weight) and fee (days),
  glue `+`. Wanting rate: `days>3` makes fee 0, a term of 0, skipped. Wanting
  fee: rate is never 0, taken: 1.
- 14 x: `distance(ax, ay, bx, by)`: x-difference and y-difference, glue
  hypot, each takes the other: 2. `midpoint(ax, ay, bx, by)`: x-mean and
  y-mean, glue tuple, each takes the other: 2. Total 4. (y: `Point` is one
  value, so each is one job: 0.)
- 21 y: `price` the only public part; jobs unit (length) and counted
  (boards), glue product. Wanting unit: `boards=1` makes counted a factor of
  1, skipped. Wanting counted: unit is 6 or 9, taken: 1.
- 23 y: as 02 y (fee 9 or 0): 1.
- 25 x: as 02 y (`postage` alone, fee can be 0, rate never): 1.
- 27 x and y: `shipping_label(customer, warehouse)`: the From block (works on
  `warehouse`) and the To block (works on `customer`), glue formatting. The To
  block is done alone by `Customer.label` (differs by fixed text "To: "); the
  From block is done only by `shipping_label`, which also does the To block: 1
  on each side.
- 29 y: `prepare` and `bulletin`, the only public parts; jobs celsius and
  shout, glue tuple: 2.
- 31 x: `setup(env, user)`: jobs port and greeting, glue tuple. `serve`
  (port, with fixed text) runs greeting on `""` and discards it; `welcome`
  runs port on `{}` and discards it; both jobs done, as a value thrown away is
  still done. Each job's best part takes the other: 2.
- 32 x: `prepare` as in the rule's own example; `forecast` and `alarm` each
  call it and discard half: 2.
- 38 x: `price` lambda, `base(tier) * (2 if express else 1)`: wanting the
  base passes `express=False` (factor 1); wanting the factor takes the base: 1.
  (`tier` is public and alone, but the base table is done only by `price`.)
- 52 x: `notify_billing/support/security` and `on_*`: two jobs, subject
  (truncated, prefixed summary) and body (detail with footer), glue the
  `send` call; every public part doing either does both: 2.
- 63 y: `shipping(zone, weight_kg)` the only public part; jobs rate (zone)
  and band (weight), glue product. Wanting band: `zone="domestic"` gives rate
  1.0, a factor of 1, skipped. Wanting rate: band never 1, taken: 1.
- 65 y: `prepare` the only public part; celsius and shout: 2.

### Judgment calls

1. 02 y, 23 y, 25 x: a fee that some argument sets to 0 counts as a term of
   0, so the caller wanting the rate skips it.
2. 21 y and 63 y: a factor that a particular data argument (`boards=1`,
   `zone="domestic"`) makes 1 counts as skipped, though no flag exists for it.
3. 14 x `norm(x, y)` = `hypot(x.value, y.value)`: glue over two field reads,
   no job before the glue: 0 (not 2 as for `distance`).
4. 14 x `midpoint`: zero inputs for the unwanted axis still return a `Y`, so
   it is not skipped: 2.
5. 26 x `encode` = `dumps(rounded(v))` and 33 x `row` = join of `quoted`
   fields: a pipeline on one value is one job, so plain dump / plain join is
   no job of the package: 0.
6. 33 y: the inline quoting in `contact_row`/`note_row` works on the record
   with the join, so it is one job with it, not a separate quoting job: 0.
7. 27: the From block is a job of its own, distinct from `Address.label`,
   because it also reads `warehouse.name`: 1 on both sides.
8. 52 y `notify(mailer, team, summary, detail)`: subject and body both read
   `team`, so one job: 0. 52 x: the `on_*` summary f-strings are glue of raw
   parameters, not jobs.
9. 56 x and y `discount`: the member term is multiplied by `total`, so it works
   on `total`, as in the `fare` example: one job, 0 on both sides.
10. 05 y `area(w, h, unit)` etc.: both conversions read `unit`, so one job;
    05 x `parse` converts the width it parsed, so one job: 0 on both sides.
11. 13 x `Client.get` and 13 y `get_*`: the retry tests what `send`/`get`
    returns, so one job with it: 0.
12. 38 y `if express: return base * 2` is the `fare` form, one job: 0; 38 x
    the factor form: 1.
13. 09 y `report(sales, html)`: whichever format is unwanted is skipped by the
    flag: 0.
14. 31: named `app.py` with `serve`, but no premise and no entry point, so a
    library.
15. 03 y, 12 y, 46 y, 48 x, 60 y: `__post_init__` / `assert` validation is
    work on the value it checks, not a job of its own.

### On the rule

- "One job wherever it runs" and "pieces differing only in fixed text are one
  job, wherever written" pull against structure.rule's per-part grouping by
  common data: 33 y's quoting, written three times, is a job by the first and
  not by the second. I followed structure.rule (call 6).
- Skipping by an argument does not say whether the argument must exist to
  select (a flag) or may be ordinary data that happens to neutralize a job
  (calls 1, 2). I read "however it is written" as allowing data; read the
  other way, 02 y, 21 y, 23 y, 25 x and 63 y become 2 each.

## Counter 2

# Unseen-callers count, notes

Applications (premise): 07, 10, 24, 30, 37, 47, 49, 55, 59, all 0. No
side of any other pair declares an entry point, so all others are
libraries.

### Nonzero counts

- 02 y: `postage` is the only public part, jobs rate (weight) and fee
  (days), glued by `+`. Wanting rate: `days>3` makes fee a term of 0,
  skipped. Wanting fee: rate is never 0, taken: 1.
- 14 x: separate `X`/`Y` parameters. `distance`: x-difference and
  y-difference glued by `hypot`, 1 each; `midpoint`: x-mean and y-mean
  glued by a tuple, 1 each. No public part does any of the four alone
  (`nearest` does both differences too): 4.
- 21 y: `price` only, jobs unit (length) and counted (boards), glued by a
  product. Wanting unit: `boards=1` makes counted a factor of 1, skipped.
  Wanting counted: unit is 9 or 6, never 1, taken: 1.
- 23 y: as 02 y (`days>1` gives fee 0; rate never 0): 1.
- 25 x: as 02 y, `postage` only: 1.
- 29 y: `prepare`/`bulletin`, celsius and shout, each taken with the
  other: 2.
- 31 x: `setup`, `serve`, `welcome` all run both port and greeting
  (`serve` and `welcome` throw one away, still done): 1 each, 2.
- 32 x: `prepare`, `forecast`, `alarm` all run celsius and shout: 2.
- 38 x: `price` = base(tier(weight)) * (2 if express else 1), the rule's
  own `price` example: 1.
- 52 x: `notify_billing`/`_support`/`_security`, the rule's `notify_*`
  example (subject from summary, body from detail, fixed prefix and
  footer): 2.
- 63 y: `shipping` only, rate (zone) times band (weight). Wanting band:
  `zone="domestic"` gives rate 1.0, a factor of 1, skipped. Wanting rate:
  band is never 1, taken: 1.
- 65 y: `prepare` only, celsius and shout: 2.

### Judgment calls

1. 02 y, 23 y, 25 x: a data argument that makes a job yield 0 (fee at
   long delivery times) counts as "a term of 0", so the job is skipped.
2. 21 y, 63 y: likewise a data argument giving a factor of exactly 1
   (`boards=1`, `zone="domestic"`) skips that job.
3. 14 x: `norm(x, y)` counted as one job (no work on either coordinate
   beyond the `hypot` glue); `scale` is one job, both halves reading `k`.
4. 52 y: `notify(team, ...)`: subject and body both read `team`, a common
   value, so one job: 0. This differs from the `notify_*` example, where
   the prefix is fixed text.
5. 33: quoting is one job wherever applied (identical pieces on different
   fields); the join is glue: 0 on both sides.
6. 13, 15, 54: retry, cache and redaction each test or work on what the
   fetch/read yields, so one job with it (and each is skippable by
   `attempts=1`, `cache=False`, `raw=True` anyway): 0.
7. 05 y: the conversion inside `area`/`perimeter`/`diagonal` shares
   `unit`, so one job with them, and `"mm"` skips it anyway: 0.
8. 38 y: `if express: return base * 2` has the `fare` shape (the test
   works on base), one job: 0.
9. 20: `with_shipping`'s addition of `shipping` taken as part of the total
   job (and `shipping=0` makes it a term of 0): 0.
10. 27: `and` in `deliverable` taken as glue; each `in_zone` has its own
    public method either way: 0.
11. 06: `split` inside `person`/`address`/`order` is worked on by the
    unpacking, so part of the one record job; `split` is public alone: 0.
12. 31: treated as a library despite the module name `app.py`, since no
    entry point is declared.

### On the rule

- "Some argument makes the job change nothing" is satisfiable by plain
  data, not just flags (calls 1 and 2). Read literally it lets a caller
  wanting `rate` pass a nonsense `days`; I followed the letter, but the
  examples only show flags and explicit factors, and the counts for 02,
  21, 23, 25, 63 swing by 1 on this reading.
- "Other jobs" of a part is unclear when a job (e.g. `to_mm`, `split`)
  runs inside a part as a piece the structure rule fuses into that part's
  one job. I counted only jobs the structure rule would keep separate.

## key.tsv

```
nn	pair	x	y
01	moves/equal/restated-or-shared--2-users	after	before
02	moves/cut/good-untangled--2x3	after	before
03	moves/re-represent/good-entry-as-signed-amount	after	before
04	moves/equal/method-or-function	before	after
05	moves/lift-or-lower/lift-good-units	after	before
06	moves/lift-or-lower/lift-bad-stripping	before	after
07	held-out/whole-or-split--2x2-one-parameter	b	a
08	moves/generalize/bad-rule-table	after	before
09	moves/cut/good-report-flag	after	before
10	held-out/whole-or-split--2x2-one-record	b	a
11	moves/lift-or-lower/lower-good-builtins	before	after
12	moves/re-represent/good-light-as-literal	after	before
13	moves/lift-or-lower/lower-good-retries	after	before
14	moves/cut/bad-point-in-x-and-y	after	before
15	moves/drop-or-defer/drop-good-cache-option	before	after
16	moves/re-represent/bad-enum-as-ints	before	after
17	moves/re-represent/bad-config-as-tuple	after	before
18	moves/degrees/good-localized-to-eliminated	after	before
19	moves/drop-or-defer/drop-bad-annotation--1-field	after	before
20	moves/generalize/bad-registry-of-one	after	before
21	premise-test/whole-or-split--2x2-product--unseen-callers	b	a
22	moves/restrict/bad-durations-in-seconds	before	after
23	moves/cut/good-untangled--2x2	after	before
24	held-out/sum-in-composer-or-callee	a	b
25	moves/cut/good-untangled--3x3	before	after
26	moves/lift-or-lower/lower-bad-money-encoder	after	before
27	moves/cut/good-customer-and-its-address	before	after
28	moves/restrict/good-ids-as-ints	before	after
29	moves/cut/good-unbundled--user-needs-both	after	before
30	held-out/named-or-bare--1-site	b	a
31	moves/fold/bad-unrelated-into-one	after	before
32	moves/cut/good-unbundled--users-need-one	before	after
33	moves/drop-or-defer/defer-bad-csv-quoting	before	after
34	moves/equal/special-or-general--2-rules	after	before
35	moves/degrees/bad-localized-constant-restated	before	after
36	moves/equal/match-for-elif	after	before
37	premise-test/whole-or-split--2x2-sum--whole-codebase	b	a
38	moves/re-represent/bad-functions-as-lambdas	after	before
39	moves/drop-or-defer/drop-bad-annotation--2-fields	after	before
40	moves/re-represent/bad-record-as-dict	before	after
41	moves/drop-or-defer/drop-bad-annotations	after	before
42	moves/re-represent/bad-dispatch-by-name	after	before
43	moves/restrict/good-mode-as-literal	after	before
44	moves/degrees/good-restated-to-localized--4-users	after	before
45	moves/drop-or-defer/defer-good-combined-flags	after	before
46	moves/degrees/good-restated-to-checked	before	after
47	held-out/whole-or-split--2x2-chained	b	a
48	moves/degrees/bad-checked-to-localized	before	after
49	held-out/whole-or-split--2x2-product	a	b
50	moves/equal/renamed	after	before
51	moves/fold/bad-temperature-flag	before	after
52	moves/generalize/good-one-notify	before	after
53	moves/fold/good-point-and-vector	after	before
54	moves/lift-or-lower/lower-bad-redaction-in-store	after	before
55	held-out/bundle-or-split--3-users-need-both	b	a
56	moves/re-represent/bad-branches-as-arithmetic	before	after
57	moves/equal/reordered	before	after
58	moves/degrees/bad-localized-with-flags	after	before
59	held-out/whole-or-split--3x3-chained	b	a
60	moves/re-represent/bad-player-as-index	before	after
61	moves/lift-or-lower/lower-bad-flag--2-of-3	before	after
62	moves/drop-or-defer/drop-bad-transfer-check	after	before
63	moves/cut/bad-split-by-region	after	before
64	moves/re-represent/bad-names-as-letters	after	before
65	moves/cut/good-unbundled--no-user	after	before
```
