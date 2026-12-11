# The theory's verdicts on the twelve unjudged pairs, before any is judged

> [!DRAFT] agent-authored 2026-12-11 by `simple-f11n`, vetoable. Committed
> before the owner reads `test/examples/unjudged/PACKET.md` (the pairs as
> pushed in "abde0a3", `design-scorer`'s unit 014). Nothing here is to be
> changed once a verdict is read; what the verdicts then show goes below a
> line at the foot.

The theory is `formalization.md`'s THREE_QUANTITIES with UNNEEDED_TRACED and
CHOICE_IS_USE: a design costs its reader its cases, its uses and the facts
it leaves to trace. Each side's three counts were put to the cone of the 43
judged pairs under all four pairings of the blind counts
(`trash/simple-f11n/predict.py`); a verdict is committed where every price
in every cone gives it.

## How each quantity was counted

Written before counting, and the same as for the judged pairs but where
marked.

- case: the scorer's paths, summed over parts
- use: the scorer's names and lookups, and
  - a choice passed at a call: a literal argument that picks among the
    callee's cases or instances (`floor=True`; the `2` of `share(price, 2)`).
    The scorer counts no name for it
  - corrected, as for `equal/method-or-function`: a field read through a
    parameter is the same use annotated or not. The scorer counts it a name
    only where the annotation tells it; here it is counted on both sides, so
    it cancels, and the annotation's own name is the one use that differs
- traced: `formalization.certification.d/untold.rule.md`, by my own count
  and not a blind counter's: an unannotated parameter is one; a dummy
  argument is one; a position unpacked and discarded is one

## Committed: the judge can refute each

Counts are (case, use, traced), side `a` then side `b`.

- `annotated-or-not--1-field`: (1, 1, 0) against (1, 0, 1). Simpler: `a`,
  annotated. A fact traced costs more than a use.
- `annotated-or-not--2-fields`: (1, 0, 1) against (1, 1, 0). Simpler: `b`,
  annotated. The same.
- `bundle-or-split--no-user`: (2, 1, 0) against (2, 1, 0). A tie: the sides
  differ in nothing the theory counts.
- `bundle-or-split--users-need-one`: (4, 3, 4) against (4, 3, 0). Simpler:
  `b`, split. Each user of the bundle fills a slot and discards a result.
  This is the theory's first commitment.
- `bundle-or-split--user-needs-both`: (4, 3, 0) against (3, 2, 0). Simpler:
  `b`, the bundle. The one user crosses the cut.
- `whole-or-split--2x2`: (4, 0, 0) against (5, 2, 0). Simpler: `a`, whole.
- `whole-or-split--2x3`: (6, 2, 0) against (6, 0, 0). Simpler: `b`, whole.
- `restated-or-shared--2-users`: (4, 2, 0) against (4, 0, 0). Simpler: `b`,
  restated.
- `kept-or-lowered--2-of-3`: (6, 6, 0) against (6, 3, 0). Simpler: `b`,
  kept in the two. The flag costs each of three callers a use and saves no
  case.

## Open: the verdict measures one ratio, a use against a case

- `whole-or-split--3x3`: (7, 2, 0) against (9, 0, 0). `a`, split, is simpler
  exactly where a case costs more than a use.
- `restated-or-shared--4-users`: (6, 4, 0) against (8, 0, 0). `a`, shared,
  is simpler exactly where a case costs more than two uses.
- `special-or-general--2-rules`: (3, 4, 0) against (4, 2, 0). `a`, general,
  is simpler exactly where a case costs more than two uses.

Committed of the three together, since they turn on one ratio:

- the last two get the same verdict
- if either of them favours its side `a`, so does the first
- a tie on any of them puts the ratio exactly at its threshold, which the
  other two must then agree with

So of the eight ways to call the three unequal, the theory admits three:
(split, shared, general), (split, restated, special), (whole, restated,
special).

## Where the theory's own definitions part

Found in the counting, and not resolved in the theory's favour:

- what a part that only composes costs. The scorer gives every part a path,
  so `postage` calling `rate` and `fee` is a case. `formalization.moves-derived.md`
  said "three by three pays" at every price in the cone, taking the composer
  as free: 3 cases saved against 2 uses. Counted as the judged pairs were
  counted, it is 2 cases against 2 uses, and open. The committed verdicts
  use the count the theory was tested with. Where the owner calls the split
  of 3 by 3 simpler, both readings stand; where the whole, the page's
  sentence falls.
- whether two rules that share no data, in one function, multiply. The
  scorer says 9 paths for the whole 3 by 3. A reader may see 3 and 3. Read
  that way the whole is simpler at every size, and the theory would have
  committed "whole" for 3 by 3. It did not; this is the reading to return to
  if the owner calls the whole simpler there.
- CHOICE_IS_USE's note that the scorer already counts an argument among its
  names was false for a literal (`design-scorer`, unit 014). The choices
  above are counted by hand.

## How it is scored

Nine committed verdicts. Each one the owner calls otherwise is a
refutation, of the theory or of the count beneath it, and which is said
then. The three open pairs refute it only together, by a combination
outside the three admitted.

---

## After the verdicts (2026-12-11)

Nothing above was changed. The owner's words are in
`test/examples/threshold-judging/PACKET.md`; `design-scorer`'s join is `VERDICTS.md`
beside it.

- committed, nine
  - agreed, four: both annotated pairs, plainly; `bundle-or-split--users-need-one`,
    which the owner had read the theory's direction on; `kept-or-lowered--2-of-3`,
    "roughly equal", kept ahead
  - refuted, four: `bundle-or-split--no-user` (a tie committed; split,
    plainly), `bundle-or-split--user-needs-both` (the bundle committed;
    split, plainly), `whole-or-split--2x2` and `--2x3` (the whole committed;
    split, plainly)
  - not borne out, one: `restated-or-shared--2-users` (restated committed; a
    tie, unclear)
- open, three: split at 3 by 3, "obvious"; shared at 4 users, plainly;
  special against general a tie, unclear. The theory admitted three
  combinations and this is none of them: it had the last two agree
- the theory is refuted, at its centre. It held that a part costs nothing
  for holding two concerns, and the owner calls the separated side plainly
  simpler in all six pairs that separate, with no user, with users of one,
  and with a user of both. The fallback named above, that two rules sharing
  no data add in one function, is refuted with it: it had the whole simpler
  at every size
- what stands, by blind counts of the twelve: a fact traced costs more than
  a use, and a bundle more than a part. FOUNDATION's seven prices, which this
  theory cut down to three, rank, admitted and not predicted, every pair
  the owner called clear but
  one (two by one untold count), once a step that only combines results
  is read as joining nothing
  (`formalization.md`, THREE_REFUTED, BUNDLE_FORCED, GLUE)
