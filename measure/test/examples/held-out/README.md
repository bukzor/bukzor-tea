# Held-out pairs: a test of the counting rule as frozen at 75838a3

> [!DRAFT] agent-authored 2026-12-11 by unit 020 of the moves plan
> ([brief]), vetoable: the choice of pairs, and the readings expected.

Step 2 of [the held-out test][todo]: eight pairs built after
`structure.rule.md` and `untold.rule.md` froze at 75838a3, by the todo's
"Principles for choosing the pairs". The model's verdicts are
`simple-f11n`'s to commit (step 4), on the blind counts (step 3); the
owner's packet and its key are the coordinator's. None is written here.

A draw from Python's `secrets` put each pair's two designs at `a/` and
`b/`; it is recorded nowhere but in the code. Each side is a case like any
other, its `rows.json` and `diagnostics.json` written by `pnpm run
record:examples`, which `examples.test.ts` and `program.test.ts` check. No
moves test reads this directory. The code carries no comment, and its names
say nothing of what is tested.

The reading expected is the builder's, not the model's commitment: the
scorer's rows here for a part, a case and a use, the builder's own count of
the rest by the frozen rules, and `standing` in
`../../../formalization.certification.d/tests/test_price_cone.py` over the
cone of the pairs ranked, by each of its four pairings of blind counts.
**Forced**: one verdict (a side, or a tie) holds at every price in the
cone, by every pairing. **Permitted**: one side never wins, but a tie is
possible. **Open**: either side wins at some price.

| pair | what differs | principle served | reading expected |
| --- | --- | --- | --- |
| `whole-or-split--2x2-product` | rules of 2 and 2 cases on two parameters, their results multiplied, in one function or each in its own with a composer | GLUE's second gap, a product of two results; and where GLUE and the rule it replaced count differently | forced, either way the gap is read: the two readings force opposite verdicts |
| `whole-or-split--2x2-one-record` | the same, added, on two fields of one record: in one function, or two functions given the fields, with a composer | GLUE's first gap, two fields of one parameter | forced, as frozen; read the other way, forced the other way |
| `whole-or-split--2x2-one-parameter` | the same, two rules each reading one shared parameter, the results returned as a pair | a split the rule reads as one job (SHARING_IS_DATA): common data, though the rules are independent | forced |
| `whole-or-split--2x2-chained` | a rule of 2 cases, then a rule of 2 cases working on its result, in one function or each in its own with a composer | a split inside one concern | forced |
| `whole-or-split--3x3-chained` | the same at 3 by 3 | a split inside one concern, at SPLIT_INSIDE's threshold, which the 55 leave open | open |
| `bundle-or-split--3-users-need-both` | two jobs sharing nothing, returned together by one function, or each by its own; three callers each needing both halves | SEPARATION_ALWAYS, a cut crossed by three users needing both | forced, with each caller's unpacking of the pair counted untold, as the 55's counters counted unpacks; uncounted, open by the second structure count |
| `named-or-bare--1-site` | a rate written once as a number, or named by a module constant | a forced order outside GLUE: a fact traced against a use | forced |
| `sum-in-composer-or-callee` | two results added in the composer, or the second rule's function given the first result and adding to it | GLUE's "decide by moving the glue" | forced: the sides differ in nothing counted |

Kept out, and why:

- other numbers of callers needing both: two are forced by BUNDLE_FORCED
  even with the unpacks uncounted, and with them counted every rung is
  forced, so a ladder adds only length. Without unpacks the callers would
  need a record type, which nothing here counts
- a split of straight-line jobs joined by formatting: the amended rule
  reads it open, the rule it replaced forced, but such a split adds two
  cases, so the pair tests a price before it tests GLUE

## The cover letter changed while the owner judged

The owner asked, while judging (2026-12-12, verbatim):

> am i meant to take each of these exmaples as the entire world of code or
> is there outside references not shown?

The first answer, `design-scorer`'s in chat and in the letter at ef023c8,
misread it as a question about imports. It said each side imports only
the standard library, and that its uncalled functions are "its entry
points, called from outside". The owner clarified (verbatim):

> you've misunderstood the question entirely, i suspect.
> is there more code that references *to* the given code, or not?
> Not literally; I know there's literally no references to these code.
> What I mean is,. in the hypothetical world of any particular example, is
> the code shown meant to represent the *entire* codebase, or not?

The second answer, in the letter at 2bb894e: each side is the whole
program, no code outside it refers to it, and a function nothing in it
calls is only where the program starts. The pairs were built, counted and
predicted on that reading.

[brief]: ../../../.claude/moves.kb/2026-12-11-020-held-out-pairs.md
[todo]: ../../../../.claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md
