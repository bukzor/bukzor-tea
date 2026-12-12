# Unseen callers of the 22 pairs whose premise is known, counted blind
By `callers.rule.md` as of 2faa485, by two counters, on copies renumbered and their sides renamed x and y (`key.tsv` below); the two counts agree on every pair, and `callers.tsv` holds them rejoined to the pairs' names.

## Counter 1

# Unseen-caller counts, blind count 1

Applications (count 0 by rule): 04, 07, 08, 10, 12, 13, 15, 16, 22.

### Nonzero counts

- 01: jobs rate-from-weight, fee-from-days. x: `rate`, `fee` each alone, 0. y: only `postage` does either, taking the other: 1 + 1 = 2.
- 02: same jobs. x: only `postage`, 2. y: `rate`, `fee` alone, 0.
- 05: jobs celsius, shout. x: `celsius`, `shout` alone, 0 (`bulletin` is glue). y: `prepare` and `bulletin` both do both: 2.
- 09: jobs unit-price-from-length, counted-boards. x: `unit`, `counted` alone, 0. y: only `price`, 2.
- 11: jobs celsius, shout. x: 0. y: only `prepare`, 2.
- 17: jobs temperature (celsius, formatted by `forecast`), text (shout, applied to the fire message by `alarm`). x: `prepare` does both; `forecast` also runs the shout on `""`, `alarm` also runs the conversion on `0.0`; every public part doing either job does the other: 2. y: `celsius`, `shout`, `forecast`, `alarm` each do one: 0.
- 19: jobs rate, fee. x: only `postage`, 2. y: 0.

### Judgment calls

1. 03, 18: the clamp (`at_least_zero`, or inline `x if x > 0 else 0`) tests the difference it is given, so it is one job with that subtraction, not a second job; `refund` etc. each do one job on both sides: 0/0.
2. 17: a part that runs a job on a dummy argument (`prepare(f, "")`, `prepare(0.0, ...)`) does that job, since the job runs when it is called.
3. 17: fixed text added around a converted value (`forecast`, `alarm`) is work on that value, so jobs were taken at the grain {temperature, text}, not four.
4. 20: x's `floor` flag selects whether the clamp runs; the clamp works on `amount`, so `balance` is one job and a caller wanting the net figure passes `floor=False` (a choice, not a bundled job): 0/0.
5. 06, 21: the dataclass `Order` with its fields is a part doing no job beyond holding data; the one function does one job: 0/0.
6. Parts identical on both sides were counted, not skipped; since each count is per side, they add equally (here, nothing).

### On the rule

- The rule asks for "each job of the package", but `structure.rule.md` defines jobs only within a part. I took the package's jobs as the jobs found by applying that rule to the largest public part doing each, split wherever any side splits them; the grain (see call 3) is not fixed by the text and can change a count.
- "Does a job" by calls includes dummy-argument calls (call 2); the rule does not say whether a job done on a throwaway value is forced on the caller.

## Counter 2

# Unseen-caller counts, out-2

Applications (0 by rule): 04, 07, 08, 10, 12, 13, 15, 16, 22.

### Nonzero counts

- 01 y: jobs `rate` (from weight) and `fee` (from days); the only public part doing either is `postage`, which does both: 1 + 1 = 2.
- 02 x: same jobs, only `postage` public: 2.
- 05 y: jobs `celsius` and `shout`; public `prepare` and `bulletin` both do both: 1 + 1 = 2.
- 09 y: jobs `unit` (from length) and `counted` (from boards); only `price` public: 2.
- 11 y: jobs `celsius` and `shout`; only `prepare`: 2.
- 17 x: jobs celsius (with forecast's formatting) and shout (with alarm's message); `prepare` does both, `forecast` also runs the shout half on `""`, `alarm` also runs the celsius half on `0.0`: best part for each does 1 other: 2.
- 19 x: jobs `rate` and `fee`, only `postage`: 2.

### Judgment calls

1. 03, 18: the clamp to zero is one job with the subtraction it clamps (it tests the difference), so each public function is one job, whether or not `at_least_zero` is shared: 0 both sides.
2. 05 x, 01 x and alike: a public wrapper that only glues (`bulletin`, `postage`) adds no job; callers can reach each job alone through the public helpers: 0.
3. 17: fixed text formatting (`"... degrees"`, `"fire in the ..."`) is work on the one value, so forecast/alarm fold into the celsius/shout jobs rather than being jobs of their own; and the discarded half of `prepare` counts as a job that runs when called, even though its result is thrown away.
4. 20 x: `balance(..., floor=False)` does the net job without the clamp running, since the flag only selects; a part "does" the clamp only where it runs on that call. Also the clamp is one job with the net (it tests `amount`). So 0 both sides.
5. 14: `half`, `tenth`, `share` each one job; differing helpers do not bundle: 0.
6. 06, 21: sides differ only in an annotation; nothing to count: 0.

### On the rule

- "The jobs of the package" is not defined; I took them as the jobs the structure rule finds inside the parts, with work-on-one-value (formatting, clamping) folded into the job it works on. A finer split (formatting as its own job) would change 17 and 20.
- "Does a job" with a selecting argument (20) is ambiguous between "can run" and "must run"; I read it per call.

## key.tsv

```
nn	pair	x	y
01	moves/cut/good-untangled--3x3	after	before
02	moves/cut/good-untangled--2x2	before	after
03	moves/degrees/good-restated-to-localized--4-users	after	before
04	held-out/named-or-bare--1-site	a	b
05	moves/cut/good-unbundled--user-needs-both	after	before
06	moves/drop-or-defer/drop-bad-annotation--1-field	before	after
07	held-out/sum-in-composer-or-callee	b	a
08	held-out/whole-or-split--2x2-chained	a	b
09	premise-test/whole-or-split--2x2-product--unseen-callers	b	a
10	held-out/whole-or-split--2x2-product	a	b
11	moves/cut/good-unbundled--no-user	after	before
12	held-out/bundle-or-split--3-users-need-both	b	a
13	held-out/whole-or-split--3x3-chained	a	b
14	moves/equal/special-or-general--2-rules	before	after
15	held-out/whole-or-split--2x2-one-parameter	b	a
16	held-out/whole-or-split--2x2-one-record	b	a
17	moves/cut/good-unbundled--users-need-one	before	after
18	moves/equal/restated-or-shared--2-users	before	after
19	moves/cut/good-untangled--2x3	before	after
20	moves/lift-or-lower/lower-bad-flag--2-of-3	after	before
21	moves/drop-or-defer/drop-bad-annotation--2-fields	before	after
22	premise-test/whole-or-split--2x2-sum--whole-codebase	a	b
```
