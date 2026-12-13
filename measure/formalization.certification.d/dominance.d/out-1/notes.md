# Dominance classes, classifier out-1

## Conventions used on every pair

- **Units.** `R` = non-blank lines read, `E` = lines edited, `R+E` per
  change; `leak` = 0/1 per caller of the affected public function. Sizes
  below are non-blank lines per definition (def line included).
- **Read is guarantee-bounded** (design.md): a single function body is read
  whole (anything in one scope may depend on anything); a called function
  whose signature excludes the change is not read; duplicated sites with no
  shared definition force reading the whole package (nothing bounds the
  search).
- **Cost of a change on a side = its cheapest safe implementation.** Safe
  means every public function still meets R′.
- **Every public function's result is part of R** (callers exist for each).
  A change to a concept (the fee, the base price, the shout) changes every
  public function that computes that concept; a helper whose name fixes its
  contract (`at_least_zero`, `half`) keeps it, and the change is routed
  around it.
- **Noise:** a difference of ≤2 lines in `R+E` on one change, with equal
  leak. Anything at 3 or more counts.
- **Standard changes** (beside values, cases, output form): the *cross
  change*, where one part's concept comes to depend on an input it does
  not take; the *composite* that touches every part (every value changed);
  *wanted alone*, a sub-result a caller wants without the rest. A caller
  obtaining a sub-result only by passing a dummy argument counts as not
  having it (that is an unnamed coupling); the package must add a function
  (E≈2, more if extracted from a monolith).
- For factored (public helpers) vs monolith, the cross change costs the
  factored side `R = helper + composite`, `E = 3` (signature, body, call),
  `leak 1` per helper caller; the monolith `R = whole`, `E = 1`, `leak 0`.
  n* = Δ(R+E)/Δleak on that change, when the factored side is cheaper in
  `R+E` beyond noise.
- **Weight label:** `width` where the monolith also wins composites beyond
  noise; `n` where the only loss is leak on cross changes with a crossover
  (below n* that side dominates); `changes` otherwise.

## Pairs

### 01 — equal
R: `tax(net) = net × 0.2`. x names the rate (`VAT_RATE`), y inlines it.
- rate value: x R3 E1 = 4; y R2 E1 = 3 (Δ1, noise).
- rate depends on a new input: both change `tax`'s signature, leak 1; R+E Δ1.
- rate wanted alone: `tax(1.0)` on both; x also has `VAT_RATE`. Equal.
One use site, so the name saves nothing; its read cost is within noise.

### 02 — trade-off, width
R: toll by axle band (12/8/4) halved before 6h, doubled from 17h. x monolith
`toll` 12; y `base` 7, `adjusted(price, hour)` 7, `toll` 2 (16).
- one band value/threshold/new band: x 13; y R9 E1 = 10. y.
- cross (hour adjustment depends on axles): x 13, leak 0; y R9 E3 = 12,
  leak 1 per `adjusted` caller. R+E noise; x wins on leak.
- composite (all values): x 18; y 22. x (Δ4).
- base or adjustment wanted alone: y 0; x extracts a function. y.

### 03 — equal
Mirror of 01 (`commission = sale × 0.05`; y names the rate). Same costs.

### 04 — y dominates
R: `describe(n)` → (sign label, parity label). x monolith 10; y `sign` 5,
`parity` 5, `describe` 2 (12). Both helpers take the full input `n`, so no
cross change needs a signature change.
- sign/parity threshold, text, new case: x 11-12; y 8-9. y.
- describe's output form: x R10 E1; y R2 E1. y.
- cross (parity label depends on sign): y edits `parity(n)` body, R5-7,
  leak 0 (parity's concept changed, callers want it); x R10 E2. y.
- a new input for one part: per caller, y leaks only to callers of that
  part and `describe`; x to every `describe` caller. y ≤ x.
- composite: x 10 vs y 12 (noise). Wanted alone: `describe(n)[0]` needs no
  dummy, so equal.

### 05 — trade-off, changes
R: `Order(item, quantity)`; `is_bulk = quantity > 100`. x untyped
parameter, y `order: Order`.
- threshold: equal.
- is_bulk comes to read another Order field (e.g. exempt items; or a new
  defaulted field): y leak 0 (callers pass Order); x leak 1 per caller
  passing a duck-typed object, which x's contract allows. R+E equal.
- is_bulk accepts other quantity-bearing objects: x 0; y edits the
  annotation (E1-3). x.
- Order's field changes type: y has a checker diagnostic; x a search over a
  7-line package. Noise.

### 06 — trade-off, n (n* = 3)
R: postage = weight rate (12/7/4) + speed fee (9/5/0). x monolith 14; y
`rate` 7, `fee` 7, `postage` 2 (16).
- one value/threshold/new band: x 15; y 10. y.
- cross (fee depends on weight, or rate on days): x 15, leak 0; y 12, leak 1
  per helper caller. n* = 3/1 = 3.
- composite: 14 vs 16 (noise). Wanted alone: y.
Below n* = 3 y dominates.

### 07 — trade-off, changes
R: °F→°C and uppercase+"!". x `prepare(f, text)` → pair; y `celsius(f)`,
`shout(text)`.
- formula/suffix: equal (R2 E1).
- cross (the shout includes the temperature): x R2 E1, leak 0; y `shout`
  gains `f`, R2 E2, leak 1. x.
- one part gains an input (shout punctuation): R+E equal; x leaks to every
  `prepare` caller, including °C-only ones; y only to `shout` callers. y.
- °C wanted alone: y 0; x dummy text or new function. y.

### 08 — trade-off, width (n* = 8)
R: firing time = chain heat(load) → soak → cool → finish, each a threshold
on the running total. x `heat`/`soak`/`cool`/`finish` 5 each + `firing` 2
(22); y monolith 17.
- one stage's threshold/increment: x R7 E1 = 8; y 18. x.
- cross (soak depends on load): x R7 E3 = 10, leak 1 per `soak` caller; y
  18, leak 0. n* = 8.
- cross needing an earlier stage's value (cool threshold on heat): x reads
  all 22 and rewires `firing`; y R17 E1-2. y.
- composite: x 22+E vs y 17+E (Δ5). y. Stage wanted alone: x.

### 09 — equal
Identical code; x declares `__all__ = ["penalty"]`, y lists all three. Per
the brief, public = no leading underscore, so both expose the same three
functions; every change costs alike (adding a public function edits
`__all__` on both). See judgment calls.

### 10 — trade-off, changes
R: three formatters (card/shelf/menu) of cups = ceil(ml/250) and caption
`Name:`. x public `cups(ml)`, `heading(name)` (2 each) + formatters 2 each;
y `portion(ml, name)` → pair 2 + formatters 3 each.
- cup size/rounding, caption form, one formatter's text: equal/noise.
- cross (amount depends on name, or caption on amount): x changes `cups`'
  signature + 3 call sites, R8 E5 = 13, leak 1 per `cups` caller; y edits
  `portion`, 3, leak 0. y.
- caption gains an input all formatters take: x R8; y R11, edits equal;
  y also leaks to amount-only `portion` callers. x.
- one part wanted alone: x 0; y dummy/new function. x.

### 11 — trade-off, changes
R: postage = rate (7/4 at 500 g) + fee (9/0 at 1 day). x `rate` 5, `fee` 5,
`postage` 2 (12); y monolith 10.
- one value/threshold: x 8; y 11. x.
- cross: x 10, leak 1; y 11, leak 0. R+E noise; y wins on leak.
- composite 12 vs 10 (noise). Wanted alone: x.

### 12 — trade-off, changes
R: dues = tier (30/18 at 12 visits) + joining (15/0 at 1 month). x monolith
10; y `tier` 5, `joining` 5, `dues` 2. Costs mirror 11 with sides swapped:
y wins local and wanted-alone; x wins the cross change on leak (R+E Δ1).

### 13 — y dominates
R: four amounts (refund, shortfall, days_late, overdraft), each a difference
floored at 0. x clamps inline in each (3 lines ×4); y `at_least_zero` 2 +
four 2-line functions.
- the floor rule changes for all four: x: four sites, no definition, R12 E4
  = 16; y: `at_least_zero` keeps its named contract, so route through a new
  helper and repoint four calls, R6 E6 = 12, leak 0 (editing
  `at_least_zero` itself would be R+E 3 with leak 1, not needed). y.
- one function's formula or floor: x R3 E1; y R2 E1. Noise.
- floor wanted alone: y 0; x adds a function. y.

### 14 — trade-off, changes
R: postage = rate (7/4) + fee (9/5/0). x `rate` 5, `fee` 7, `postage` 2
(14); y monolith 12.
- one value/threshold/band: x 8-10; y 13. x.
- cross on fee (fee depends on weight): x 12, leak 1; y 13. Noise; y wins on
  leak. Cross on rate: x 10 vs y 13, n* = 3.
- composite noise. Wanted alone: x.
Since one cross change loses outright on leak, no n bounds it: `changes`.

### 15 — x dominates
R: refund and shortfall, each a difference floored at 0. x `at_least_zero`
2 + two 2-line functions; y clamps inline (3 lines ×2).
- the floor rule changes for both: x inlines the new rule at the two call
  sites (helper keeps its named contract), R4 E2 = 6; y R6 E2 = 8. Noise,
  x ≤ y.
- one function's formula or floor: x R2 E1; y R3 E1. Noise.
- floor wanted alone: x 0; y adds a function. x.

### 16 — trade-off, changes
R: spendable and statement show credits−debits floored at 0; audit shows it
unfloored. x `balance(c, d, floor)` 5 holds the floor, consumers pass the
flag; y `balance(c, d)` 2, the floor duplicated in `spendable` and
`statement` (5 each).
- floor rule (value, or removed): x R5 E1 = 6; y two sites without a
  definition, R14 E2 = 16. x.
- one job switches floor mode: x R2 E1; y R5 E2-3. x.
- net formula (e.g. a fee deducted): x R5 E1 = 6 (the flag logic shares the
  scope); y R2 E1 = 3. y (Δ3).
- floored balance wanted alone: x `balance(…, True)`, y `spendable`. Equal.

### 17 — trade-off, changes
Same as 05 with sides swapped: x types `label(order: Order)`, y does not.
`label` already reads both fields; the typed side's win is a change making
`label` read a new defaulted field (duck-typed callers of y leak); y wins
widening `label` to other item/quantity objects (x edits the annotation).

### 18 — trade-off, changes
Mirror of 10: x `prepare(f, text)` → pair, used by bulletin/ticker/headline
(3 each); y `celsius`, `shout` (2 each), formatters 2 each.
- cross (shout includes temperature): x edits `prepare`, leak 0; y `shout`
  gains `f` + 3 call sites, leak 1. x.
- one part gains an input: y reads less; x leaks to °C-only `prepare`
  callers. y.
- one part wanted alone: y. Values, formats: equal/noise.

### 19 — trade-off, changes
R: `bulletin(f, text)` → (°C, uppercase+"!"). x composes public `celsius`,
`shout`; y `prepare` (same pair) and `bulletin = prepare`.
- formula/suffix: equal.
- cross on the shout concept (shout includes temperature): x `shout` gains
  `f` + bulletin call, R4 E3 = 7, leak 1; y edits `prepare`, 3, leak 0. y.
- one part gains an input: equal R+E; y leaks to °C-only `prepare` callers.
  x.
- °C wanted alone: x 0; y dummy/new function. x.

### 20 — trade-off, changes
R: price = unit (9/6 at length 8) × counted (one free at 12 boards). x
`unit` 5, `counted` 5, `price` 2; y monolith 10. As 11: x wins local (8 vs
11) and wanted alone; y wins the cross change (counting depends on length)
on leak, R+E Δ1.

### 21 — different
Both compute `water(celsius)` and `light(month)` identically; y also
provides `schedule(celsius, month)` → `"<water> L, <light> h"`, a formatted
output x does not produce anywhere. Not a sub-result of a shared job, so the
requirements differ.

### 22 — trade-off, width
R: toll = base (8/4 at 2 axles), halved before 6h. x `base` 5, `adjusted` 5,
`toll` 2 (12); y monolith 8.
- one value/threshold: x 8; y 9. Noise.
- cross (adjustment depends on axles): x 10, leak 1; y 9. y.
- composite: 12 vs 8 + E (Δ4). y.
- base wanted alone: x 0; y dummy hour or extraction. x.

### 23 — trade-off, changes
R: cost = rate (200/120 at 2 guests) × billed nights (one free from 7). x
monolith 10; y `rate` 5, `billed` 5, `cost` 2. Mirror of 11: y wins local
and wanted alone; x wins the cross change on leak (R+E Δ1).

### 24 — y dominates
R: deposit = price // 2, tip = bill // 10. x `half`, `tenth` (2 each) +
consumers; y `share(amount, parts)` + consumers.
- the rounding rule for all shares: x two sites without a definition, R8 E2
  = 10; y R2 E1 = 3. y.
- one job's fraction (deposit a third): x R4 E1; y R4 E1. Equal.
- one job's rounding: equal.
- a share for another fraction wanted alone: y 0; x adds a function. y.

### 25 — trade-off, changes
R: charge = usage (3/min, capped at 300) + connection (50/10 at zone 1). x
`with_connection(amount, zone)` adds the fee; y `connection(zone)` returns
it.
- fee values/threshold: equal.
- combination rule (fee depends on the amount, e.g. a percentage): x edits
  `with_connection`, R5 E1, leak 0; y `connection` gains `amount`, R7 E3,
  leak 1. x.
- charge itemized (usage and fee apart), or fee wanted alone: y R2 E1; x
  needs the fee alone (dummy `with_connection(0, z)` relies on additivity,
  or a new function), R7+ E2+. y.

### 26 — trade-off, changes
R: `Order(quantity, distance)`; delivery = packing (5/2 at 3) + carriage
(12/4 at 100). x monolith `delivery` 10; y `packing(quantity)` 5,
`carriage(distance)` 5, `delivery` 2. As 12: y wins local and wanted alone;
x wins the cross change (carriage depends on quantity) on leak, R+E Δ1.

### 27 — y dominates
R: letter = 50 + 2/g, parcel = 90 + 3/g. x `postage(grams, parcel: bool)`;
y `letter(grams)`, `parcel(grams)`.
- a rate or base: x R5 E1; y R2 E1. Noise (y).
- one kind gains an input (letter size): x changes `postage`'s signature,
  leak 1 to every caller; y leak only to `letter` callers. y.
- a third kind: x cannot extend a bool; cheapest is a separate function
  (R5 E2 = 7, leak 0); y R2 E2 = 4. y.
- a rule common to both kinds: both edit two returns. Equal.
- one kind wanted alone: `postage(g, False)` passes a real input, not a
  dummy. Equal.

### 28 — trade-off, n (n* = 3)
R: `forecast(f)` → "°C degrees", `alarm(room)` → shouted "fire in the …".
x public `celsius`, `shout`; y `prepare(f, text)` → pair, each consumer
passing a dummy for the half it ignores.
- formula/suffix: equal.
- one part gains an input: y changes `prepare` and edits both consumers
  (dummies), leaks to every `prepare` caller; x edits that part and its one
  consumer. x.
- one part wanted alone: x 0; y dummy/new function. x.
- cross (the shout includes the temperature; `alarm` must gain it on both
  sides): x R4 E4 = 8, leak also to `shout` callers; y R8 E3 = 11, no
  `prepare` leak. n* = 3.
Below n* = 3 x dominates.

## Judgment calls

1. **Extra public helpers are interface, not extra requirements**, when
   they are sub-results of a shared job (factored vs monolith, 13, 15,
   25) or a re-packaging of the same values (07, 27). A super-result no
   shared function computes (21's `schedule`) makes the pair `different`.
2. **A requirement change follows the concept, not just the top-level
   job.** If the fee comes to depend on weight, a public `fee(days)` must
   change, leaking to its callers. This choice produces most of the
   `trade-off` classes among factored-vs-monolith pairs. Had I let exposed
   helpers keep their old behaviour, the factored side would dominate in
   most of them (04-like). Helpers whose names fix their contract
   (`at_least_zero`, `half`, `shout` in 28 when only `alarm` changes) are
   routed around instead.
3. **Noise ≤2 lines.** This threshold decides several pairs. At ≤1, the
   2-line composite overhead counts and 04 becomes a trade-off (width), as
   do 06, 11, 12, 14, 20, 23 and 26 (width rather than n/changes). At ≤3,
   16's net-formula Δ3 drops out and x dominates 16; 06 and 28 lose their
   n* (the cross change becomes an R+E tie lost on leak) and become
   `changes`.
4. **09:** taken literally (no underscore = public), `__all__` changes
   nothing. Had `__all__` been taken as the interface, x's helpers would have
   no callers. That would make a trade-off on n: x does not leak on helper
   signature changes, while y gets a helper wanted alone free (x edits
   `__all__`).
5. **05/17:** the typed side's win rests on the untyped contract allowing
   duck-typed callers. Without them the typed side wins only a bounded
   search inside a 7-line file (noise), and the untyped side would
   dominate.
6. Dummy-argument access (`prepare(f, "")[0]`) counts as not having the
   sub-result; indexing a tuple from the same inputs (`describe(n)[0]`)
   counts as having it.

## What I found unworkable

- **n* mixes units.** Δ(read+edit) is in lines, leak is 0/1 per caller; n*
  values (3, 8) depend entirely on the line-counting convention and on
  noise.
- **R′ is underspecified for extra public functions.** Neither the brief nor
  design.md says whether a change to a concept binds every public function
  computing it. Most classes turn on this (judgment call 2).
- **"Noise you would not trust an agent to show"** is, at this size, nearly
  every read difference: an agent reads the whole ≤22-line file on either
  side. Taken literally, read drops out and only edits and leak remain.
  That would shift several classes, so I used the model's guarantee-bounded
  read instead.
- **Every R′, composites included,** cannot be enumerated. I used one
  all-parts composite per pair as its stand-in.
