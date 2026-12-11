---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/simpler.md
  - measure/claims.md
  - measure/README.md
  - measure/test/examples/threshold-judging/VERDICTS.md
  - measure/src/moves.test.ts
  - measure/formalization.md
---

# `design-for-the-misses`: the smallest change that ranks the owner's pairs

**Parent:** <https:../moves.md> (the new gate)

## Problem Statement

A design, not code. The scorer agrees on 39 of 55 judged pairs; the 16
misses are `DISAGREE` in `measure/src/moves.test.ts`, 11 of them the
owner's own pairs (`test/examples/threshold-judging/VERDICTS.md`, with the
principles the owner's verdicts indicate, checked by the owner). The
largest group: every split of entangled cases (2x2, 2x3, 3x3) and every
separation of two concerns sharing nothing was plainly simpler, while the
scorer prices the parts and uses a split adds above the tangle it removes.
Next: reading a field of an unannotated parameter costs nothing, so an
annotation scores worse. The formalization finds that the judged pairs
force a price on a bundle above a part's, and leave open whether a
split's uses cost anything (`formalization.md`, BUNDLE_FORCED,
SEPARATION_ALWAYS, UNTANGLED_UNRANKED; `simpler.md`, FIXED_BUNDLE_PRICE).

Find the smallest change to the scorer's model that ranks these rightly
without losing an agreement, keeping PROPERTIES and INVERSES
(`simpler.md`). The owner prefers removal and reduction to addition, and
"a smaller, more careful adjustment" to a change of aim: the scorer prices
a design as it stands, and ENABLES_FURTHER is served by that so long as no
move's gain is hidden (THIRD_DESIGN). Say for each proposed change which
principle it follows, and check it does not hide a move's gain.

Use the recorded `rows.json` of every moves pair to compute what each
candidate would score: which pairs it fixes, which it breaks, and the
window of any price it sets. A price chosen only because it lands in a
window is tuning: say so. Name the misses no candidate reaches, and why.

Write the design in this file, under Final report: the change, its
claims for `claims.md` in the ledger's notation (signed `+`, `(todo)`),
the pairs it ranks, and what a build unit would touch. Edit no ledger and
no scorer code.

Scope: this file, and scratch in the repository's `trash/019/`.

## Steps

- [x] Per part, each candidate's count from the pair's sources by Python's `ast`, beside each side's recorded `rows.json` (`trash/019/features.py`). The base gives 39 of 55, and its misses are exactly the 16 in `DISAGREE` (`evaluate.py`, `evaluate.out`)
- [x] Each candidate alone, then together; each price's window, the others held (`windows.py`, `windows.out`). The concern count gives 2 on five spellings of a 2 × 2 (`respell/probe.py`)

## Decisions

- Concerns are joined by what the cases' tests read, never by the step that combines their results. The blind counters joined the untangled wholes through that step, so they counted a composer differently from the whole it came from (UNTANGLED_UNRANKED). By this rule the 2 × 2 holds 2 concerns, whole or split. It matches the first blind job count on 47 of 55 pairs and the second on 46. The differences are six combining steps, tuple elements read as one job, an artifact of the approximation, and the second count's composer in `user-needs-both`.
- Declined, each tried:
  - a delegation paying no path: fixes nothing;
  - whitespace telling itself (UNTOLD_SELF_EVIDENT): with CHOICE it ranks `cut/good-report-flag`, but it hides the gain of naming a restated delimiter;
  - a positional constant counted untold: ranks `special-or-general` the rule-of-three way, 9 against 6, not as its tie;
  - concerns counted per expression: these depended on spelling.
- A restated rule counts k − 1, FOUNDATION's agreements. UNTOLD counts a constant k times, and k breaks the 2-users tie.

## Open Questions

- The 2-users tie holds only with a restated rule priced at exactly 2. The owner's rule of three would need a new price in (1, 2). TIE_EXACT decides it.
- SEPARATION_ALWAYS: at 4, a cut gains with one user needing both halves, ties with two, and loses from three, since each such user pays a name and a path per half.
- The concern rule was written after the verdicts were seen. A blind count by it is owed (UNTANGLED_UNRANKED).

## Final report

**The change**, six parts. None breaks an agreement. The first four rank 10 of the owner's 11 misses (49 of 55). The last two narrow UNTOLD (51 of 55; base 39):

1. BUNDLE (FIXED_BUNDLE_PRICE, SPLIT_SEPARABLE): `cut/good-unbundled--no-user` 7 > 3, `--user-needs-both` 9 > 7; `cut/good-untangled--2x2` 8 > 7, `--2x3` 10 > 8, `--3x3` 13 > 9.
   - The window is (3, 26). Its lower edge is derived: what a cut that saves no case adds, a composer's path and two names. Its upper edge rests on `cut/bad-split-by-region` alone.
   - 4, the least whole price in it, is convention: tuning in the brief's sense.
2. FIELD_READ (TOLD_OR_READ): `drop-bad-annotation--1-field` 3 < 4, `--2-fields` 4 < 5. The price is a name's 1; the window is (½, ∞). Not tuned.
3. RESTATED_RULE (RESTATED_COSTS): `degrees/good-restated-to-localized--4-users` 14 > 10, and `equal/restated-or-shared--2-users` ties 6 = 6, at UNTOLD_PRICE, which the tie pins exactly. It adds 2 to the simpler side of `lower-bad-flag--2-of-3`, where `statement` restates `spendable`'s floor.
4. CHOICE, as designed (CHOICE_CLASSES): `lift-or-lower/lower-bad-flag--2-of-3` 11 < 12 at 1 a bit; the window is (⅔, ∞).
5. CODE_RESTATED: `re-represent/bad-enum-as-ints` 11 < 14.
6. LOOKUP_CASES (RESPELL_HIDES): `re-represent/bad-dispatch-by-name` 15 < 17.

**Gains and properties.** Each part shows a gain that today's count hid: cut, annotate, share, keep a rule out of a flag, re-represent. None hides a gain that was shown; BUNDLE_BLIND names what stays hidden. BUNDLE is FIXED_PRICE_KEEPS_MOVES's price: a move between bundles keeps the score, a merge of what shares nothing raises it by 4, and a split inside one concern keeps the bundles. Parts 2 to 6 count per place or per component, as UNTOLD and LOOKUPS do. Every count is a function of the text, so INVERSES holds.

**Unreached.** `cut/good-report-flag` needs UNTOLD_SELF_EVIDENT, declined above, or a choice priced above 2 a bit, which is tuning. `equal/special-or-general--2-rules` ties only with exactly 1 more on the general side, but its literals choose no case, so ½ a choice each would be tuning; HELD_OUT leaves it out of every cone. `bad-functions-as-lambdas` and `bad-names-as-letters` lose what names tell, and layout (015); NAME_FLOOR (017) is a unit of its own.

**Claims for `claims.md`:**

* BUNDLE+ (todo) <- FIXED_BUNDLE_PRICE SPLIT_SEPARABLE BUNDLE_UNSCORED UNTANGLED_UNRANKED: a part pays 4 for each concern it holds beyond its first. A component holds a concern for each group of its cases, two cases joining where one's test reads what the other's test reads or its arms assign, or one is tested inside the other. Telling no case apart, it holds one if it has a constant or a lookup, and none if it only hands data to the package's parts. A step combining the groups' results joins none of them, so moving that step into a composer keeps the concerns
  * BUNDLE_PRICE+ (todo) <- BUNDLE SPLIT_SEPARABLE: 4, the least whole price above 3, what a cut saving no case adds: a composer's path and a name for each of two parts. The judged pairs admit any price in (3, 26)
  * BUNDLE_BLIND?+ <- BUNDLE THIRD_DESIGN: formulas that share no datum but meet in one straight-line expression hold one concern, and so does a flag choosing between concerns whose arms tell nothing apart, so their cut's gain stays hidden. A judged pair of either closes it
* FIELD_READ+ (todo) <- TOLD_OR_READ LOOKUPS: a field read on a value whose type the checker cannot tell is a lookup, counted per component as a told field is, and UNTOLD prices the untold type apart. So a dropped annotation saves no name and costs the trace
* RESTATED_RULE+ (todo) <- RESTATED_COSTS UNTOLD NAME_OR_RESTATE: an `if`, a conditional expression or a `match` written in k places, the same but for its locals' names, is k − 1 untold facts: the agreements nothing states. A shared rule of two cases ties at two users and gains from three. SHARE_NEVER_GAINS is retracted
* CHOICE_SCORED+ (todo) <- CHOICE CHOICE_CLASSES: a call's choice enters the score at 1 a bit, a default counting as its constant
* CODE_RESTATED+ (todo) <- UNTOLD: a 0 or 1 tested for equality (`==`, `!=`, `case`) in two places of the package is a restated code, counted as any restated constant is
* LOOKUP_CASES+ (todo) <- UNTOLD RESPELL_HIDES: a choice by an index, or by a name built at run time, whose index's declared type has k values is k untold facts, one for each case it stops telling; it is one where the type is unbounded

**A build unit touches** `src/components.ts` (the case groups), `src/columns.ts` (the `bundle` and `choice` columns), `src/parts.ts` (a member of an unknown type read as a lookup), `src/untold.ts` (parts 3, 5 and 6) and `src/contracts.ts` (each call's choice). Its tests: `properties.test.ts` (a 2 × 2 split between case groups lowers the score; a merge raises it by 4), and those of columns and untold. Then `record:examples`, and 12 entries leave `DISAGREE`. Prose: README's split bullets, SPLIT_ARITH and SPLIT_THRESHOLD_SCORED, which now hold inside one case group only.

These counts approximate the scorer through `ast`, so the build re-checks them on recorded rows. `calibrate` was not run. Another session's files in `trash/019/` are untouched.
