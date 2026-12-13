# Dominance classes, out-2

Costs are `read+edit / leak per caller` for x and y; `[k]` groups k changes that cost alike. The same figures are in `costs.tsv`.

## 01

R: tax(net) = net * 0.2. x names the rate as a public constant VAT_RATE (3 lines); y writes the literal (2 lines).

Changes:

- the rate's value: x 4/0, y 3/0
- the result's form (e.g. rounded to cents): x 4/0, y 3/0
- the rate rule (tiered or by category; VAT_RATE kept as the standard rate): x 5/0, y 4/0
- the rate wanted alone: x 0/0, y 4/0

Class: x dominates. Every change but one differs by one line (noise); x already exposes the rate, which y must extract.

## 02

R: toll(axles, hour): 12/8/4 by axles (>4, >2), halved (floor) before 6, doubled from 17. x is one function (12 lines); y splits it into public base(axles) and adjusted(price, hour) under toll (16 lines).

Changes:

- a base price or axle threshold [5]: x 13/0, y 17/0
- an hour threshold or factor [4]: x 13/0, y 10/0
- base or hour adjustment wanted alone [2]: x 20/0, y 0/0
- night rule depends on axles (cross-stage): x 13/0, y 18/1
- composite: both stages change: x 14/0, y 18/0

Class: trade-off, width. y wins hour changes and exposure; x wins changes to base prices (y's reader must also read adjusted, whose floor-halving acts on base's output), changes that cross the split (adjusted cannot see axles: its signature or contract changes, leaking to its callers), and composites (x's read is capped at 12).

## 03

R: commission(sale) = sale * 0.05. Mirror of 01: y names COMMISSION_RATE (3 lines), x writes the literal (2).

Changes:

- the rate's value: x 3/0, y 4/0
- the result's form (e.g. rounded to cents): x 3/0, y 4/0
- the rate rule (tiered; COMMISSION_RATE kept as the standard rate): x 4/0, y 5/0
- the rate wanted alone: x 4/0, y 0/0

Class: y dominates, by the same reasoning as 01.

## 04

R: describe(n) = (sign word, parity word). x is one function (10 lines); y has public sign(n), parity(n) and describe (12 lines).

Changes:

- the sign threshold or a sign text [3]: x 11/0, y 8/0
- the parity rule or a parity text [3]: x 11/0, y 8/0
- sign or parity wanted alone [2]: x 16/0, y 0/0
- parity reported only for non-negatives (cross-stage): x 11/0, y 13/0
- output form (one string instead of a pair): x 11/0, y 3/0
- composite: both stages change: x 12/0, y 14/0

Class: trade-off, width. y wins changes inside one part, output form, and exposure; x wins a rule that crosses the parts (y's describe must re-encode sign's threshold, read everything) and composites.

## 05

R: Order(item, quantity) and is_bulk(order) = quantity > 100. x leaves is_bulk's parameter unannotated; y annotates it Order. Leak is counted for is_bulk's callers only (callers that build Order pay the same on both sides).

Changes:

- the bulk threshold: x 3/0, y 3/0
- an Order field renamed or retyped [2]: x 9/1, y 9/0
- is_bulk reads another field: x 9/1, y 9/0
- is_bulk accepts another order-like type: x 0/0, y 9/0

Class: trade-off, changes. The annotation is a guarantee: on a field change a checker bounds the search, and no caller can pass a duck-typed object, so y never leaks to is_bulk's callers where x may (unfindably). It is also a second record of the input type: widening is_bulk to another order-like type costs y an annotation (or a Protocol) and x nothing. Which counts more: changes to Order's fields, or widening the accepted type.

## 06

R: postage(weight, days) = weight rate (12/7/4 above 2000/500) + speed fee (9/5/0 at <=1/<=3 days). x is one function (14 lines); y has public rate, fee and postage (16 lines).

Changes:

- a weight band value or threshold [5]: x 15/0, y 10/0
- a days band value or threshold [5]: x 15/0, y 10/0
- a band added [2]: x 16/0, y 11/0
- rate or fee wanted alone [2]: x 22/0, y 0/0
- express fee waived for heavy items (cross-stage): x 15/0, y 17/1
- composite: both stages change: x 16/0, y 18/0

Class: trade-off, width. y wins changes inside one band and exposure; x wins cross-stage rules (fee's contract changes, leaking) and composites.

## 07

R: Fahrenheit to Celsius, and text upper-cased with "!". x bundles both in prepare(f, text) -> tuple (2 lines); y has celsius(f) and shout(text) (4 lines).

Changes:

- the conversion or the shout rule [2]: x 3/0, y 3/0
- celsius or shout wanted alone [2]: x 5/0, y 0/0
- shout includes the temperature, or conversion depends on text (cross) [2]: x 3/0, y 6/1
- one part gains an input [2]: x 3/1, y 3/1

Class: trade-off, changes. y wins exposure of one part (x's callers wanting one part must pass a dummy, so x extracts); x wins a rule coupling the parts (prepare already sees both inputs; y's shout must gain a parameter, leaking). A part gaining an input leaks on both, per caller.

## 08

R: firing(load): heat 300/240 by load > 40, then soak, cool and finish, each adding a step chosen by a threshold on the running total. x has four public stage functions and a composer (22 lines); y is one function (17 lines).

Changes:

- finish threshold or increment [3]: x 8/0, y 18/0
- heat value or threshold (cascades through later thresholds) [3]: x 23/0, y 18/0
- soak or cool threshold or increment [6]: x 23/0, y 18/0
- a stage wanted alone [4]: x 0/0, y 23/0
- composite: several stages change: x 24/0, y 19/0

Class: trade-off, width. x wins changes to the last stage and exposure of any stage; y wins changes to early stages, because every later threshold reads the running total, so x's reader must read the whole chain anyway (22 > 17), and composites.

## 09

R: penalty(days, pages) = late fee (2.5/0.5 above 14 days) + replacement (20/12 above 300 pages). The code is identical except __all__: x lists only penalty, y lists all three.

Changes:

- a late-fee or replacement value or threshold [6]: x 8/0, y 8/0
- penalty combination rule (e.g. max instead of sum): x 3/0, y 3/0
- a helper's contract changes (late fee depends on pages) [2]: x 15/1, y 15/1
- a helper wanted alone [2]: x 1/0, y 0/0

Class: equal. By the brief, every name without a leading underscore is public and called; __all__ hides nothing from a direct import and no checker enforces it, so it is no guarantee: reads, edits and leaks are the same. The one difference, exposing a helper, costs x a one-word __all__ edit (noise: one line).

## 10

R: three public formatters (card, shelf, menu) of a cup count ((ml+249)//250) and a title-cased heading. x has public cups(ml) and heading(name) (10 lines); y bundles them in portion(ml, name) -> tuple (11 lines).

Changes:

- cup size or rounding: x 4/0, y 4/0
- heading form (casing, colon) [2]: x 3/0, y 3/0
- one formatter's form [3]: x 3/0, y 4/0
- cups or heading wanted alone [2]: x 0/0, y 5/0
- amount depends on name, or heading on amount (cross) [2]: x 14/1, y 3/0
- a new formatter: x 6/0, y 7/0

Class: trade-off, changes. x wins exposure of one part; y wins a rule coupling amount and heading (portion already sees both inputs; x's cups or heading gains a parameter, three call sites change and its callers leak). Formatter and rule changes are within noise.

## 11

R: postage(weight, days) = 7/4 above 500 g + 9/0 at <=1 day. x has public rate, fee and postage (12 lines); y is one function (10 lines).

Changes:

- a weight band value or threshold [3]: x 8/0, y 11/0
- a days band value or threshold [3]: x 8/0, y 11/0
- a band added [2]: x 9/0, y 12/0
- rate or fee wanted alone [2]: x 0/0, y 16/0
- express fee waived for heavy items (cross-stage): x 13/1, y 11/0
- composite: both stages change: x 14/0, y 12/0

Class: trade-off, width. Same shape as 06 with the sides swapped.

## 12

R: dues(visits, months) = 30/18 above 12 visits + 15/0 joining at <=1 month. x is one function (10 lines); y has public tier, joining and dues (12 lines).

Changes:

- a tier band value or threshold [3]: x 11/0, y 8/0
- a joining band value or threshold [3]: x 11/0, y 8/0
- a band added [2]: x 12/0, y 9/0
- tier or joining wanted alone [2]: x 16/0, y 0/0
- joining fee waived for top tier (cross-stage): x 11/0, y 13/1
- composite: both stages change: x 12/0, y 14/0

Class: trade-off, width. Same shape as 06.

## 13

R: refund, shortfall, days_late, overdraft: a difference floored at zero. x repeats the floor in each (12 lines); y has a public at_least_zero used by all four (10 lines).

Changes:

- clamp policy for all four (e.g. floor at 1; y inlines rather than leak): x 16/0, y 14/0
- clamp policy for one function only [4]: x 4/0, y 5/0
- one function's arithmetic [4]: x 4/0, y 3/0
- the clamp wanted alone: x 5/0, y 0/0

Class: y dominates. A policy change for all four is one edit in y if at_least_zero's contract may change, and otherwise (counted here) y re-points four call sites, still cheaper than x's four clones plus the search that nothing bounds. One function diverging costs one line more in y (noise). y already exposes the clamp.

## 14

R: postage(weight, days) = 7/4 above 500 g + 9/5/0 at <=1/<=3 days. x has public rate, fee and postage (14 lines); y is one function (12 lines).

Changes:

- a weight band value or threshold [3]: x 8/0, y 13/0
- a days band value or threshold [5]: x 10/0, y 13/0
- rate or fee wanted alone [2]: x 0/0, y 19/0
- express fee waived for heavy items (cross-stage): x 15/1, y 13/0
- composite: both stages change: x 16/0, y 14/0

Class: trade-off, width. Same shape as 06 with the sides swapped.

## 15

R: refund and shortfall, each a difference floored at zero. x has a public at_least_zero used by both (6 lines); y repeats the floor (6 lines).

Changes:

- clamp policy for both (x inlines rather than leak): x 8/0, y 8/0
- clamp policy for one function only [2]: x 5/0, y 4/0
- one function's arithmetic [2]: x 3/0, y 4/0
- the clamp wanted alone: x 0/0, y 5/0

Class: x dominates. With two users the clamp saves only noise on policy changes (x inlines rather than change at_least_zero's contract), and one function diverging costs x one line more (noise); x already exposes the clamp, which y must extract.

## 16

R: balance (net), spendable and statement (floored at zero), audit (net) from credits and debits. x has one balance(c, d, floor: bool) that every public function calls (10 lines); y has balance(c, d) and clones the floor into spendable and statement (14 lines). Both expose the net (x: floor=False) and the floored value.

Changes:

- floor policy for both floored outputs: x 5/0, y 12/0
- floor policy for one floored output only [2]: x 9/0, y 6/0
- the net arithmetic: x 5/0, y 3/0
- audit becomes floored: x 3/0, y 7/0
- statement's text: x 3/0, y 6/0
- audit's text: x 3/0, y 3/0
- net or floored value wanted alone [2]: x 0/0, y 0/0

Class: trade-off, changes. x wins changes to the floor policy that hold for both floored outputs (one site against two unnamed clones), flooring audit, and statement's text; y wins a floor policy for one output only (x must stop passing the flag and inline) and the net arithmetic (x's balance carries the flag logic). Which counts more: shared-policy changes or per-output divergence.

## 17

R: Order(item, quantity) and label(order) = "{quantity} x {item}". x annotates label's parameter Order; y does not. Mirror of 05.

Changes:

- label's form (order, separator) [2]: x 3/0, y 3/0
- an Order field renamed or retyped [2]: x 9/0, y 9/1
- label reads another field: x 9/0, y 9/1
- label accepts another order-like type: x 9/0, y 0/0

Class: trade-off, changes, as 05 with the sides swapped.

## 18

R: three public formatters (bulletin, ticker, headline) of a Celsius value and a shouted title. x bundles both in prepare(f, text) (11 lines); y has celsius and shout (10 lines).

Changes:

- the conversion or the shout rule [2]: x 3/0, y 3/0
- one formatter's form [3]: x 4/0, y 3/0
- celsius or shout wanted alone [2]: x 5/0, y 0/0
- title includes the temperature, or conversion depends on text (cross) [2]: x 3/0, y 14/1
- shout gains an input: x 15/1, y 14/1

Class: trade-off, changes. As 07: y wins exposure; x wins a rule coupling the parts (y's shout gains a parameter at three call sites and leaks).

## 19

R: bulletin(f, text) = (Celsius, shouted text). x has public celsius, shout and bulletin (6 lines); y has prepare, bundling both, and bulletin returning prepare (4 lines).

Changes:

- the conversion or the shout rule [2]: x 5/0, y 5/0
- bulletin's form: x 3/0, y 3/0
- celsius or shout wanted alone [2]: x 0/0, y 5/0
- shout includes the temperature (cross): x 8/0, y 5/0
- composite: conversion, shout and bulletin all change: x 9/0, y 6/0

Class: trade-off, changes. x wins exposure of one part; y wins a rule coupling the parts (one line in prepare) and composites (4 lines against 6). Which counts more: exposure or coupled and composite changes.

## 20

R: price(boards, length) = 9/6 per board above 8 ft, times the boards counted (one free at 12 or more). x has public unit, counted and price (12 lines); y is one function (10 lines).

Changes:

- a unit band value or threshold [3]: x 8/0, y 11/0
- the board-count rule [3]: x 8/0, y 11/0
- unit or counted wanted alone [2]: x 0/0, y 16/0
- board discount depends on length (cross-stage): x 13/1, y 11/0
- composite: both stages change: x 14/0, y 12/0

Class: trade-off, width. Same shape as 06 with the sides swapped.

## 21

R: x provides water(celsius) and light(month); y provides those and also schedule(celsius, month), a formatted "{water} L, {light} h" that x does not compute.

Changes:

- a water band value or threshold [3]: x 6/0, y 8/0
- a light band value or threshold [5]: x 8/0, y 10/0
- schedule's text: x NA/NA, y 3/0

Class: different. y meets a requirement (the schedule text) that x does not. On the shared functions y's reader must also read schedule (2 lines more).

## 22

R: toll(axles, hour): 8/4 above 2 axles, halved (floor) before 6. x has public base, adjusted and toll (12 lines); y is one function (8 lines).

Changes:

- a base price or axle threshold [3]: x 13/0, y 9/0
- the night rule [2]: x 8/0, y 9/0
- base or adjustment wanted alone [2]: x 0/0, y 14/0
- no night discount for big vehicles (cross-stage): x 13/1, y 9/0
- composite: both stages change: x 14/0, y 10/0

Class: trade-off, width. As 02 with the sides swapped; x's only win is exposure, since y's whole function (8 lines) is barely longer than one of x's stages plus its composer (7).

## 23

R: cost(nights, guests) = 200/120 per night above 2 guests, times the nights billed (one free at 7 or more). x is one function (10 lines); y has public rate, billed and cost (12 lines).

Changes:

- a guest rate band [3]: x 11/0, y 8/0
- the nights rule [3]: x 11/0, y 8/0
- rate or billed wanted alone [2]: x 16/0, y 0/0
- free night only for small parties (cross-stage): x 11/0, y 13/1
- composite: both stages change: x 12/0, y 14/0

Class: trade-off, width. Same shape as 06.

## 24

R: deposit(price) = price // 2, tip(bill) = bill // 10. x has public half and tenth (8 lines); y has a public share(amount, parts) (6 lines).

Changes:

- the deposit or tip fraction [2]: x 5/0, y 5/0
- rounding for every share: x 10/0, y 7/0
- rounding for one job only [2]: x 5/0, y 5/0
- a share by arbitrary parts wanted alone: x 7/0, y 0/0
- a half or a tenth wanted alone [2]: x 0/0, y 0/0

Class: y dominates. A rounding rule for every share is one site in y and two in x; y's share already gives a half or a tenth by a direct call (no dummy), and any fraction, which x would have to add; per-job changes cost the same.

## 25

R: charge(minutes, zone) = usage (3 per minute, capped at 300 above 100 minutes) + connection (50/10 above zone 1). x has public usage, with_connection(amount, zone) and charge; y has public usage, connection(zone) and charge (12 lines each).

Changes:

- a usage band value or cap [3]: x 8/0, y 8/0
- a zone band value or threshold [3]: x 8/0, y 8/0
- the connection fee wanted alone: x 11/0, y 0/0
- connection charge depends on usage (proportional, or waived at the cap) [2]: x 8/0, y 14/1

Class: trade-off, changes. y wins exposure of the connection fee (x's with_connection(0, zone) relies on the fee being additive, so x extracts); x wins a connection charge that depends on usage (with_connection already sees the amount; y's connection cannot, so its contract or signature changes and leaks).

## 26

R: Order(quantity, distance); delivery(order) = packing (5/2 above 3) + carriage (12/4 above 100). x is one function (10 lines plus Order); y has public packing, carriage and delivery (12 lines plus Order).

Changes:

- a packing band value or threshold [3]: x 11/0, y 8/0
- a carriage band value or threshold [3]: x 11/0, y 8/0
- packing or carriage wanted alone [2]: x 16/0, y 0/0
- free carriage for big orders (cross-stage): x 11/0, y 13/1
- composite: both stages change: x 12/0, y 14/0

Class: trade-off, width. Same shape as 06.

## 27

R: postage of a letter (50 + 2 per gram) or a parcel (90 + 3 per gram). x is postage(grams, parcel: bool) (5 lines); y has letter(grams) and parcel(grams) (4 lines).

Changes:

- a base or per-gram rate [4]: x 6/0, y 3/0
- a third kind added: x 9/1, y 4/0
- a rule shared by all kinds (rounding, surcharge) [2]: x 7/0, y 6/0
- dispatch on kind wanted by a caller: x 0/0, y 7/0

Class: trade-off, changes. y wins rate changes (read one 2-line function) and a third kind (x's bool cannot hold it: the parameter changes and every caller leaks); x wins a caller wanting the kind chosen at run time (y must add a dispatcher). Which counts more: new kinds or dispatch by flag.

## 28

R: forecast(f) = "{Celsius:.0f} degrees", alarm(room) = shouted "fire in the {room}". x has public celsius and shout (8 lines); y bundles them in prepare(f, text), and forecast and alarm call it with a dummy for the other half (8 lines).

Changes:

- the conversion rule: x 5/0, y 9/0
- the shout rule: x 5/0, y 9/0
- forecast's or alarm's form [2]: x 3/0, y 4/0
- celsius or shout wanted alone [2]: x 0/0, y 5/0
- conversion or shout gains an input or rejects some inputs [2]: x 6/1, y 11/1

Class: x dominates. Each job uses one half, so bundling couples them through dummy arguments: a change to either rule makes y's reader check both jobs against the dummy (the alarm's 0.0, the forecast's ""), and an input change touches prepare and both jobs and leaks to every prepare caller. y wins nothing beyond one line.

## Judgment calls

1. **Units.** Read is non-blank lines a cold reader must read, by the counting of
   `split-test.md`: the definition changed, the composer that calls it, and any
   definition whose output or range the change depends on; a one-function body
   is read whole. Edit is lines changed or added. Leak is 0 or 1 per caller of
   the public name affected.
2. **Noise.** A read+edit difference of one line with equal leak is noise. It
   applies to dominance as well as to `equal`: 01, 03, 13 and 15 dominate only
   because their one-line losses are taken as noise. At these sizes an agent
   reads the whole file with one call, so no log could show a one-line read
   difference.
3. **"Different" only when a computation is missing.** Sides whose public names
   differ but whose computations can each be had from the other side's
   interface (07, 19, 25, 27, 28) are compared, not classed `different`; the
   interface shape shows up through the changes. Only 21 (a format x never
   computes) is `different`.
4. **Exposure counts dummy calls as unavailable.** "Result wanted alone" costs
   zero only where a public name gives it by a direct call. Getting it through a
   dummy argument (`prepare(f, "")[0]`, `with_connection(0, zone)`, `tax(1.0)`)
   relies on the other half or on linearity, so the other side is charged an
   extraction. `share(amount, 2)` is a direct call (24). The rate constants of
   01 and 03 count as public names like functions.
5. **A public helper's contract may be kept by inlining.** When a change
   falsifies what a public helper's name promises (13, 15), I priced the route
   that keeps the helper and re-points or inlines its users (no leak), rather
   than one that changes the helper and leaks. Where no such route exists
   because the helper cannot see a needed input (cross-stage rules), the leak
   is counted.
6. **`__all__` is no guarantee (09).** The brief defines public as "no leading
   underscore", and nothing enforces `__all__` on a direct import. If
   `__all__` were taken as hiding the helpers, x would dominate 09 (leak 0
   against 1 on helper-contract changes; y's only edge, exposure, is one word
   of `__all__`).
7. **Annotations (05, 17).** A parameter annotation is a checker guarantee: it
   bounds the search on field changes and keeps duck-typed callers out, so the
   annotated side never leaks to them. Widening the accepted type is a real
   change, which the unannotated side already meets at no cost. Hence a
   trade-off, not a dominance. If widening is ruled out (the annotation is no
   decision), the annotated side dominates both.
8. **Composites count** (`split-test.md` finding 2). In every factored-against-
   one-function pair, a change touching every part favours the shorter side,
   and a rule crossing the parts costs the factored side its public helper's
   contract. So every such pair (02, 04, 06, 08, 11, 12, 14, 20, 22, 23, 26) is a
   trade-off weighted by width, as in `split-test.md` finding 5.
9. **No `n*` given.** In no pair does a single change trade read+edit against
   leak with the two sides' best routes: the leaking side also loses or ties on
   read+edit. Every trade-off turns on which changes count, or on width.

## What I found unworkable

- **`n` is not one number when the interfaces differ.** Leak is per caller, but
  the two sides' callers call different names (x's `prepare` callers are not
  y's `shout` callers), so `n* = Δ(read+edit)/Δleak` compares counts of
  different populations. I counted leak per caller of the affected name.
- **The "result wanted alone" change decides most verdicts.** Combined with
  "every public name is called", it rewards whichever side already exposes
  more, while the cost of that exposure appears only on changes that falsify a
  helper's contract, where the brief gives no rule for whether keeping the stale
  helper (no leak) or changing it (leak) is the change. My rule 5 is a choice.
- **Noise is left to the classifier** and at these sizes (2 to 22 lines) it
  decides the dominances: with a zero-line threshold 01, 03, 13 and 15 become
  trade-offs.
