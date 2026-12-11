# Blind structure count, second counter

Counts are in `counts.tsv`. Only places where the sides differ were counted.

## Nonzero counts

- 01: y copies 4. The weight-band thresholds (1, 5, 20) are written in `domestic`, `europe` and `world` (2), and so is the band price ladder (3/6/12/30), with each zone's rate folded into it (2).
- 03: x copies 1. The signed net (credit minus debit) is written in both `balance` and `combine`.
- 05: y copies 2. The field-strip comprehension is in `person`, `address` and `order`.
- 06: y copies 1. `COLOURS` lists the colour names again, after the `Colour` literal.
- 07: x choices 2: `report(..., html=True)` and `report(..., html=False)`. y copies 1: `total = sum(...)` is in both `html_report` and `text_report`.
- 10: x copies 2. The boiling point and the freezing point are each written in both units (212/100 and 32/0), where `to_celsius` could serve. y copies 1: the label format `f"{degrees:.0f} U"` is in both label functions.
- 11: x copies 2. `Customer.label` and `Customer.in_zone` repeat `Address`'s label format and its zone check.
- 15: x copies 1: `round(..., 2)` for usd and for tax. y copies 1: `MONEY` names the keys `usd` and `tax` again, which `price_json` also writes.
- 17: y copies 2. The step "convert to mm before measuring" is in `area`, `perimeter` and `diagonal`. Choices: x 2, the two `to_mm(..., unit)` calls in `parse`. y 9, the three calls in `describe` that pass `s.unit` and the six `to_mm(..., unit)` calls inside geometry.
- 18: y choices 2, the two `read(raw=True)` calls in `audit` and `leaked`.
- 19: y copies 6. The tuple positions are bare constants: `[0]`, `[1]` and `[2]` are each written at three sites.
- 21: y copies 3. The `id is None` test is in `load`, `link` and `display_name` (2), and the `int(id)` conversion is in `load` and `link` (1).
- 22: x copies 2. The CSV quoting rule is written three times (contact name, note author, note text).
- 23: x copies 9. Three notify functions each repeat the 60/57 truncation (2), the footer format (2) and the `[team]` subject format (2). Each also writes its team name in both the subject and the body (1 per team, so 3).
- 24: y copies 5. The retry loop is in three functions (2), and each function writes its path twice, once for the call and once for the raise (3).
- 25: x copies 2. The rate 0.2 is written at three sites.
- 27: x copies 1. "Status 1 is pending" is written in both `label` and `can_cancel`.
- 28: y copies 2: the key `"add"` is written at `register` and at the two `apply` sites. Choices: x 1, `reduce(add, ...)`. y 3, `reduce(lambda ...)` and the two `apply("add", ...)` calls.
- 32: y copies 2. The exactly-one-lit invariant is restated in part in `stop`, `go` and `caution`, where x asserts it once.
- 33: y copies 5. Dict keys are string constants: `"salary"` is written 3 times (2), `"manager"` 3 times (2), and `"name"` twice (1).
- 34: x choices 3, the three call sites of `check` that pass `word`, `strip` or `hyphens`. y copies 3: the lowercase-alphanumeric check is in username and tag (1), and the length-bounds check is in all three (2).
- 35: x copies 2. The insufficient-funds check is in three callers.
- 36: y jobs 1. `setup` bundles reading the port and making the greeting, which share no data.
- 38: x copies 3. `assert player in (0, 1)` is in four functions.
- 41: x copies 1. `COLOURS` repeats the `Colour` literal, as in 06y.
- 42: y copies 2. The minute (60) and hour (3600) parsing is in both `retry_delay` and `session_lifetime`.

## Judgment calls

1. 01y: I counted the band price ladder as its own rule, apart from the thresholds. If the 1 kg price changes, all three zone functions must change, because the zone rate is folded into each ladder.
2. 03x: `combine`'s net and `balance`'s signed sum count as one rule, the debit sign convention.
3. 06y/41x: the `COLOURS` tuple counts as a copy of the `Colour` literal. The zip tuple `(light.red, light.yellow, light.green)` does not count: it is the one place that maps fields to colours. A `__post_init__` assert that names all the fields (20x, 32x, 41y) is the single statement of the invariant, so 0.
4. 07x: `report`'s html and text branches share `sales`, `lines` and `total`, so it is one job (0), not two.
5. 07y: the `"\n".join` in both reports is not counted as a shared rule, because the two formats could diverge.
6. 10x: the `fahrenheit` field passed to the `Temperature(...)` constructor is not counted as a choice: it is a field stored in a record. 17y's `Sheet(..., unit)` is treated the same way.
7. 10y: the duplicated label format counts as a copy.
8. 15y: `MONEY` restating keys that `price_json` writes counts as 1. The `key` argument in `rounded`'s recursion counts as data, not a choice.
9. 17y: the per-function conversion step counts as a duplicated order of steps (2), even though each site calls `to_mm`.
10. 17: `unit` counts as a selecting argument at every call that passes it, including the internal `to_mm` calls (x 2, y 9).
11. 18y: `read(raw)` is one job, because both branches read `lines`.
12. 19y and 33y: positional indices and dict-key strings count as constants written out at several sites, not as names.
13. 21y: the three `None` checks count as one rule (how "no user" is represented), although each site responds to it differently.
14. 23: team email addresses are not counted as copies of team names, because they could change independently. The `@example.com` domain appears three times on both sides, so it cancels.
15. 23y: passing a `Team` record counts as data, not a choice.
16. 24y: the path written twice in each function counts as a copy.
17. 28: `reduce(f, ...)` counts as a choice on both sides, and the `register("add")` decorator does not count (it defines, it does not pick). The `"add"` key repeated in y counts as copies.
18. 34y: the length-bounds check with different bounds in three functions counts as one check stated three times.
19. 38y: the literal `"white"` at several sites is not counted, since it is the type's own value, like x's 0/1.
20. 39: `quote`'s `round_price(amount, "up")` is identical on both sides, so it cancels (0/0).
21. 42y: the duplicated m/h branch counts as two rules (60 and 3600), not one block.

## On the rule itself

- The copies count has no clear line between "a value written at several sites" and "a name used at several sites" when the value is a literal type member, a dict key or a tuple index (19, 33, 38). The rule says names are not counted, but these are constants in effect.
- For choices, it is unclear whether a selecting value stored in a record field (10x, 17y) is a choice at construction or no choice at all. As it stands, the rule lets a flag escape the count by riding inside data.
- For jobs, the test "they work on common data" is satisfied by almost any branch of a function that builds one output (07x), so a mode-split function rarely counts. The example of different arguments per branch is the only case that clearly counts.
- Parametrised repetition (34y bounds, 01y ladders) does not fit "one statement could serve them all" cleanly, because the parameters differ while the form of the check is the same.

## Pairs 44 to 55, counted 2026-12-11 by another counter

### Counted

- 44: x copies 3. The clamp at zero (`v if v > 0 else 0`) is written in
  refund, shortfall, days_late and overdraft. y writes it once, in
  at_least_zero, and the other four use it.
- 48: x jobs 1. prepare returns a tuple of two computations on disjoint inputs
  (fahrenheit to celsius; text to shout). y jobs 1. bulletin returns a tuple of
  `celsius(fahrenheit)` and `shout(text)`, again disjoint inputs. x's bulletin
  only forwards to prepare: 0.
- 49: x copies 1. The floor `if amount < 0: amount = 0` is written in both
  spendable and statement. y choices 3. Three call sites pass `floor=`
  (True, True, False) to select a behaviour of balance.
- 50: x jobs 1. prepare bundles celsius and shout, as in 48. forecast and alarm
  each use only half of its result.
- 51: y jobs 1. prepare bundles celsius and shout. x's two functions each have
  one job.
- 53: y copies 1. Integer division of an amount (`amount // n`) is written in
  both half and tenth. x states it once, in share.
- 54: x copies 1. The clamp at zero is written in refund and shortfall; y names
  it once.

Pairs 46 and 52 differ only in an annotation (`order: Order` against `order`):
nothing counted.

### Judgment calls

1. Jobs in postage (45 x, 47 x, 55 y; and the delegating postage of 45 y,
   47 y, 55 x). The rate piece (weight) and the fee piece (days) share no data,
   but `rate + fee` reads both. I took "one job" as transitive (connected
   pieces), so the sum joins them into one job: 0 on both sides. A reading
   where a combining sum does not merge disjoint pieces would make every
   postage function 1, on both sides alike: still no difference. A reading
   where only pieces written inline count, not calls to helpers, would give
   45 x 1, 47 x 1, 55 y 1, and the others 0.
2. Tuple returns (48, 50, 51) do not read their elements together, so they do
   not merge. prepare and y-48's bulletin are 2 jobs each (count 1).
3. Calls count as pieces. y-48's bulletin is counted 1 even though it only
   calls two helpers. Under the inline-only reading of call 1 it would be 0.
4. 44 and 54: the four (or two) clamps answer to one requirement, that a
   reported shortfall is never negative. So they are copies, not look-alikes.
   One could argue refund and overdraft could change apart; I did not.
5. 49 x: the floor in spendable and the one in statement serve one rule (the
   shown balance is the spendable one), so they count as a copy.
6. 53 y: `// 2` and `// 10` count as two statements of one rounding rule
   (round down when dividing money), so 1. The divisors differ and belong to
   different requirements; only the division and rounding are counted as the
   copy. On a reading that counts only identical formulas this would be 0.
7. 53 x: `share(price, 2)` and `share(bill, 10)` pass plain data, not a
   selector: 0 choices.
8. 50 x: `prepare(fahrenheit, "")` and `prepare(0.0, ...)` pass dummy values
   to get at half of a bundled result. They are not selecting arguments: 0
   choices. The cost shows up in jobs instead.
9. 49 y: a `floor=` passed explicitly at every site counts, True or False.
   None is left to a default, because there is no default.

### On the rule itself

- The jobs rule says when two pieces are one job but not whether that relation
  is transitive, or what counts as a piece (an inline computation, or a call
  as well). Any function that combines its results (a sum, a format) joins
  everything under the transitive reading, so whether a piece is written
  inline or called makes no difference to the count. That left 45, 47 and 55
  invisible to all three counts.
- Copies needs a way to tell a shared rule (round down, clamp at zero) apart
  from the parameters that differ around it (the divisor). 53 depends on it.

## Jobs of the 55, recounted 2026-12-11 by the rule frozen at 75838a3, by another counter

The jobs columns of the counts are this count; copies and choices stand. Numbered by `untold.key.tsv`.

### Counted

- 01 x `shipping`: `rate` from `zone`, `band` from `weight_kg`, product is glue: 2 jobs, 1. y: 0.
- 09 x `discount`: the `total > 100` term and the `member` term, joined only by summing into the rate and the final `total * (1 - rate)`: 2 jobs, 1. y `discount`: the same two terms in one expression: 1. (`items` 0 both.)
- 23 x `notify_billing`, `notify_support`, `notify_security`: each truncates `summary` (with its fixed subject text) and builds `body` from `detail`, both only passed on to `mailer.send`: 2 jobs each, 3. y `notify`: the same two jobs (the `summary` truncation; `body` from `detail` and `team`), with `team.name`/`team.address` read only inside the subject format and the send call: 1.
- 29 x `price`: `base` from weight, then the `express` test doubles `base` (works on it, like the first `fare`): 0. y `price`: base expression times a factor set from `express`: 2 jobs, 1.
- 31 x `distance`: `ax - bx` and `ay - by` on disjoint parameters, `hypot` is glue: 1; x `midpoint`: the X sum and the Y sum on disjoint parameters, tuple is glue: 1; total 2. y: both read `a` and `b`, 0. (`scale` x is joined by `k`: 0.)
- 36 y `setup`: port from `env` and greeting from `user`, returned as a tuple: 2 jobs, 1. x: 0.
- 45 x `postage`: `rate` from `weight`, `fee` from `days`, sum is glue: 1. y: 0.
- 47 x `postage`: same shape as 45: 1. y: 0.
- 48 x `prepare`: Celsius conversion and shout, tuple is glue: 1. y: `bulletin` is glue only, 0.
- 50 x `prepare`: as 48: 1. y: 0.
- 51 y `prepare`: as 48: 1. x: 0.
- 55 y `postage`: `rate` from `weight`, `fee` from `days`, sum is glue: 1. x: 0.

### Judgment calls

1. Parts identical on both sides were not counted, per "What is not counted", even where they bundle jobs: 11 `shipping_label` (warehouse and customer, formatted together), 15 `shop_json` (prices and place), 34 `profile` (three checks into a record). Each would be the same nonzero count on both sides.
2. 01 y `shipping`: a dispatcher on `zone` whose every branch passes `weight_kg` on to a different function. Took `zone` as only selecting and every branch as working on the common `weight_kg`: one job, 0.
3. 09 x: `rate` is written by both pieces, which by the letter ("both write the same value") makes one job. Took the `rate +=` accumulator as the sum glue written through a variable, by the moving-glue test, so 2 jobs (1), matching y's single expression.
4. 21 `Directory` (both sides): `link` touches no field of `self`. Did not treat a field-less method as a group of its own; `mention` joins it to `display_name` through `id`. 0 both sides.
5. 23 y `notify`: `team.name` is read both in `body` (a job) and in the subject format string (glue). Took a raw field read inside glue as not joining jobs, so the `summary` job and the `body` job stay separate: 1. Reading it the other way (subject reads `team` and `summary`, so everything is one job) would give 0.
6. 23 x / 23 y: the fixed `"[billing] "` text added to `summary` is work on `summary` (per the rule); the f-string `"[{team.name}] {summary}"` in y is treated as glue (see 5), not as work on `summary`.
7. A raw parameter passed straight into glue (`shipping` in 28 `with_shipping`, `amount`/`order` in 23 `on_refund`) is not a job of its own. 0.
8. 31 x `norm`: `hypot(x.value, y.value)` on two raw parameters. Took it as one job (or glue only); 0 either way.
9. 22 x `note_row`: `author` and `text` are unpacked to separate locals and quoted separately, but both come from the one value `note`; counted one job, 0, per "any other value's fields are that one value".

### On the rule

- "Glue" is defined over finished results of jobs, but in practice glue expressions also read raw parameters and fields directly (calls 5, 7). The rule does not say whether such a read inside glue joins the glue to the job that reads the same value; the count for 23 y turns on it.
- "Both write the same value" (one job) conflicts with the moving-glue test when the shared value is an accumulator of separate results (call 3). The moving-glue test seems the intended authority; the rule could say so.
- "Count only where the sides differ" is ambiguous at part granularity when a file differs elsewhere but a bundling part is identical (call 1).
