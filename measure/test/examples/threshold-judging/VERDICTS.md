# The owner's verdicts, unblinded

The owner judged [`PACKET.md`](PACKET.md) on 2026-12-11; their words are
there, beside each pair. [`KEY.md`](KEY.md) maps the packet's A and B to
the directories. The theory's predictions are `simple-f11n`'s, committed
before the judging ([`formalization.unjudged-predictions.md`][pred]). The
scorer's totals are each side's recorded `rows.json` at UNTOLD_PRICE 2,
`a` against `b`, unchanged since abde0a3.

> [!DRAFT] the join is agent-authored (2026-12-11, `design-scorer`),
> vetoable; the verdicts are the owner's.

| pair | owner: simpler | plain? | theory | scorer |
| --- | --- | --- | --- | --- |
| [`bundle-or-split--no-user`][bundle-or-split--no-user]: `cut/good-unbundled--no-user` | split | plainly | tie: refuted | 3 = 3: wrong |
| [`bundle-or-split--users-need-one`][bundle-or-split--users-need-one]: `cut/good-unbundled--users-need-one` | split | narrowly but plainly | split: agrees, not blind to the theory | 11 > 7: agrees |
| [`bundle-or-split--user-needs-both`][bundle-or-split--user-needs-both]: `cut/good-unbundled--user-needs-both` | split | plainly | bundle: refuted | 7 > 5, bundle: wrong |
| [`whole-or-split--2x2`][whole-or-split--2x2]: `cut/good-untangled--2x2` | split | plainly | whole: refuted | 4 < 7, whole: wrong |
| [`whole-or-split--2x3`][whole-or-split--2x3]: `cut/good-untangled--2x3` | split | plainly | whole: refuted | 8 > 6, whole: wrong |
| [`whole-or-split--3x3`][whole-or-split--3x3]: `cut/good-untangled--3x3` | split | obvious | open: a case costs more than a use | 9 = 9: wrong |
| [`restated-or-shared--2-users`][restated-or-shared--2-users]: `equal/restated-or-shared--2-users` | tie | unclear | restated: not borne out | 6 > 4, restated: not borne out |
| [`restated-or-shared--4-users`][restated-or-shared--4-users]: `degrees/good-restated-to-localized--4-users` | shared | plainly | open: a case costs more than two uses | 10 > 8, restated: wrong |
| [`special-or-general--2-rules`][special-or-general--2-rules]: `equal/special-or-general--2-rules` | tie | unclear | open, and committed to the same verdict as the 4-users pair: refuted | 5 < 6, general: not borne out |
| [`kept-or-lowered--2-of-3`][kept-or-lowered--2-of-3]: `lift-or-lower/lower-bad-flag--2-of-3` | kept | roughly equal, not obvious | kept: agrees, weakly | 9 = 9 |
| [`annotated-or-not--1-field`][annotated-or-not--1-field]: `drop-or-defer/drop-bad-annotation--1-field` | annotated | plainly | annotated: agrees | 3 = 3: wrong |
| [`annotated-or-not--2-fields`][annotated-or-not--2-fields]: `drop-or-defer/drop-bad-annotation--2-fields` | annotated | plainly | annotated: agrees | 3 < 4, unannotated: wrong |

[pred]: ../../../formalization.unjudged-predictions.md

## The quality check, before filing

At the owner's request, 2026-12-11: whether the verdicts are self-consistent,
whether anything was missed, and what principles they indicate. [!DRAFT]
`design-scorer`'s reading, vetoable.

- **Consistent.** Each ladder points one way: split at 2x2, 2x3 and 3x3;
  separated with no user, users needing one and a user needing both;
  annotated at one field and two; shared at four users, a tie at two, and
  the two-instance generalization a tie with it. Kept beats lowered behind
  a flag, by a little: a two-copy restatement ties, and a flag mixes a
  concern in. `users-need-one` was as plain as the others ("narrowly but
  plainly"); its narrow margin is explained by the third design seen there,
  inlining the two one-use helpers, which shrinks what the split gains.
- **Nothing missed.** The three "same question again?" pairs are rungs of
  ladders by design; the verdict not moving with what users need is the
  finding. One possible slip: in `kept-or-lowered`, `statement` written in
  terms of `balance` would drop its floor; in terms of `spendable` it
  dominates both sides.
- **Principles indicated.**
  1. Untangling simplifies at any size and whatever users need: the cost is
     the tangle, a seam between separable concerns nearly free.
  2. Told beats inferred: an annotation leaves less to consider.
  3. Abstraction pays from about three instances. At two, the owner's
     ties may be habit: "my bad habits may be leaking in"; "KISS and rule of 3 actually
     encourage *against* generalizations that only have two cases, and
     recommend un-doing them where you find them" (2026-12-11). By that
     rule, the verdict at two is restated (`restated-or-shared--2-users`)
     and the two special rules (`special-or-general--2-rules`).
  4. Mixing a concern in (a flag) is worse than restating it.
  5. A part pays when it separates something (cases untangled); a part
     wrapping one expression for one user is indirection, and costs.
  6. A verdict is relative to the whole program ("unless there are other
     usages").

The owner, 2026-12-11: "The deeper unifying principle is that these
moves all make further simplifications easier to see, implement"
(ENABLES_FURTHER in [`simpler.md`](../../../simpler.md)). The slip in
`kept-or-lowered` is confirmed: `statement` in terms of `spendable`.
[bundle-or-split--no-user]: ../moves/cut/good-unbundled--no-user/
[bundle-or-split--users-need-one]: ../moves/cut/good-unbundled--users-need-one/
[bundle-or-split--user-needs-both]: ../moves/cut/good-unbundled--user-needs-both/
[whole-or-split--2x2]: ../moves/cut/good-untangled--2x2/
[whole-or-split--2x3]: ../moves/cut/good-untangled--2x3/
[whole-or-split--3x3]: ../moves/cut/good-untangled--3x3/
[restated-or-shared--2-users]: ../moves/equal/restated-or-shared--2-users/
[restated-or-shared--4-users]: ../moves/degrees/good-restated-to-localized--4-users/
[special-or-general--2-rules]: ../moves/equal/special-or-general--2-rules/
[kept-or-lowered--2-of-3]: ../moves/lift-or-lower/lower-bad-flag--2-of-3/
[annotated-or-not--1-field]: ../moves/drop-or-defer/drop-bad-annotation--1-field/
[annotated-or-not--2-fields]: ../moves/drop-or-defer/drop-bad-annotation--2-fields/
