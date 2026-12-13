# Hand counts, packet reads-1

By `measure/formalization.certification.d/reads.rule.md` as frozen at
7a56298 (READ), and the scorer's totals as `work/check.py` sums each side's
`rows.json` (SCORE). Counted by the builder, who knows which design is
which: a check that each pair does what the brief asks, not a blind count.
Facts identical on both sides (bare numbers in identical code) are left out
of both, as the rule allows.

| pair | premise | READ a | READ b | SCORE a | SCORE b | kind |
| --- | --- | --- | --- | --- | --- | --- |
| `bundle-or-split--3-users-need-both--library` | library | 4 | 6 | 12 | 15 | twin |
| `named-or-bare--1-site--library` | library | 3 | 3 | 1 | 2 | twin |
| `all-lists-three-or-one--library` | library | 14 | 6 | 7 | 7 | READ ranks, SCORE ties |
| `with-or-without-composer--library` | library | 7 | 7 | 5 | 8 | SCORE ranks, READ ties |
| `two-functions-or-one-with-flag--library` | library | 4 | 7 | 2 | 2 | READ ranks, SCORE ties |
| `four-steps-whole-or-split--whole-codebase` | whole | 18 | 9 | 13 | 16 | opposite ranks |

## Per pair

- **bundle-or-split, library.** Jobs: cups, heading; the three formatters
  are glue. a: each reader enters their own public part (1 part, 1 piece):
  2 + 2 = 4. b: every public part does both jobs; each reader enters
  `portion` (1 part, 2 pieces): 3 + 3 = 6. The twin, as the whole codebase:
  the formatters are the only entries. Scorer rows equal the twin's as
  multisets, names and lines aside (`check.py`). structure.rule and
  untold.rule: as the twin (jobs 0 / 1; three unpacks untold on the
  bundled side; no copies, no choices). callers.rule, premise-dependent:
  0 / 2 here, the twin 0 / 0 as the whole codebase.
- **named-or-bare, library.** One job. a: `commission` 1 part, 1 piece,
  the bare rate 1 fact: 3. b: 1 part, 1 piece, `COMMISSION_RATE` 1 name,
  not followed since it says what it gives: 3. Scorer rows equal the
  twin's; structure and untold as the twin (untold 1 / 0); callers 0 / 0.
- **all-lists, library.** Jobs: late fee, replacement; `penalty` is glue.
  a (`__all__` lists `penalty` alone): each reader enters `penalty` (1,
  and 1 for holding only glue), reads both names (2), follows their own
  (1 part, 2 arms): 7 + 7 = 14. b (all three listed): each enters their
  own (1 part, 2 arms): 3 + 3 = 6. The scorer does not read `__all__`.
- **with-or-without-composer, library.** Jobs: water, light; `schedule`
  is glue. On both sides each reader enters their own public part: water
  1 + 2 arms = 3, light 1 + 3 arms = 4; nobody enters `schedule`. 7 / 7.
  The scorer charges `schedule`'s row (1 path, 2 names).
- **two-functions-or-one-with-flag, library.** One job: the pieces differ
  only in constants. a (`letter`, `parcel`): the reader enters one (both
  do the job with no other): 1 part, 1 piece, 2 facts (base and rate): 4.
  b (`postage(grams, parcel)`): 1 part, 2 arms, 4 facts: 7. The bool flag
  is annotated, no fact.
- **four-steps, whole codebase.** One job: each step works on what the
  one before computes. a (four steps and `firing` composing them): enter
  `firing`, the only part nothing calls (1, and 1 for holding only glue),
  4 names, follows all four since the job runs in each (4 parts, 8 arms):
  18. b (one function): 1 part, 8 arms: 9.

## Judgment calls

- bundle-or-split b: every public part does both jobs with one other, so
  the rule ties the entries; I entered `portion`, the least to read. Any
  formatter as entry only raises b.
- two-functions a: `parcel`'s formula is not counted as `letter`'s rule
  written again, since their rates answer to different requirements;
  counted, a is 5, still below b. Without facts for bare numbers, 2 / 3.
- four-steps a: `firing`'s nested calls counted as glue only (1); counted
  as no piece at all, 17. The rank holds either way.
- whole-codebase entries and library entries otherwise as the rule states;
  no other place left open.
