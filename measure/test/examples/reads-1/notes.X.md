# Counter X: notes and judgment calls

Facts (reads rule): throughout, every bare threshold, rate or amount is
counted 1 per occurrence read; 0 is taken as plainly itself. These are the
same on both sides wherever both sides read the same code.

## `two-functions-or-one-with-flag--library` (library)

- reads, jobs: `letter` and `parcel` differ only in constants, so by the
  reads rule they are one job (pricing), one reader. a: enters `letter`
  (1 part, 1 piece, facts 50 and 2) = 4. b: enters `postage` (1, 2 arms,
  facts 50, 2, 90, 3) = 7. Taken as two jobs instead: a 8, b 14.
- choices: b's `parcel` flag selects behaviour, but no call site is in the
  package; counted 0 on both sides.
- jobs: b's `postage` branches on `parcel`, both arms working on `grams`:
  one job, 0.

## `with-or-without-composer--library` (library)

- jobs: b's `schedule` formats two results into one string with unit text
  (" L", " h"). Taken as glue, 0, following the reads rule's worked example
  in which formatters "hold only glue". Read the other way (unit text is
  fixed text on each value), it is two jobs: b would be 1.
- reads: both readers enter `water`/`light` on both sides (they do their
  job with no other); `schedule` is never opened. water 6, light 8 (3 arms
  for if/elif/else; facts 10, 14, 4, 6).
- untold: " L", " h" taken as plainly themselves.

## `four-steps-whole-or-split--whole-codebase` (whole codebase)

- reads, jobs: taken as one job, a chain in which each step tests what the
  last computed (structure finds one job in b's `firing`; moving the steps
  into functions should not change the jobs found). Alternative: four
  jobs (heat, soak, cool, finish).
- a: enters `firing` (1, +1 glue only), reads 4 names (4), follows all four
  since the job runs in each (4 x (1 part + 2 arms + 3 facts) = 24): 30.
- b: `firing` 1 part + 8 arms + 12 facts: 21.
- jobs: a's `firing` is glue (results passed on to calls), 0.

## `named-or-bare--1-site--library` (library)

- untold: a's bare 0.`all-lists-three-or-one--library` is 1; b names it.
- reads: a 1 part + 1 piece + fact 0.`all-lists-three-or-one--library` = 3; b 1 part + 1 piece + name
  `COMMISSION_RATE` read, not followed = 3, per the VAT_RATE example.

## `all-lists-three-or-one--library` (library)

- reads: a's `__all__` makes only `penalty` public, so both readers enter it
  (1, +1 glue only, 2 names, follow own: 1 part + 2 arms + 3 facts) = 10
  each, 20. b: each enters own part, 6 each, 12. The other name is read and
  not followed, as it says what it gives.

## `bundle-or-split--3-users-need-both--library` (library)

- jobs: b's `portion` returns two jobs' results as a tuple: 1. Formatters on
  both sides taken as glue only (as the reads rule's example does).
- untold: b's three `amount, caption = portion(...)` unpackings each a tuple
  position nothing names: 3. Judgment: the local names at the unpack were
  not taken as naming the positions; portion's own return not counted
  separately.
- reads: b's public parts `portion`, `card`, `shelf`, `menu` all do both
  jobs, a tie; readers enter `portion`. cups reader 1 + 2 pieces + facts 249,
  250 = 5; heading reader 1 + 2 = 3; b 8. a: cups 1 + 1 + 2 facts = 4,
  heading 1 + 1 = 2; a 6. Tuple position not counted as a fact for
  readers, following the `prepare` example. Entering at a formatter instead
  would give b 14.

## About the rules

- The reads rule's "pieces that differ only in constants are one job" and
  its "one job wherever it runs" leave job identity across a split (pair `four-steps-whole-or-split--whole-codebase`)
  unsettled; that choice moves the count more than anything else.
- "Fixed text added to one value is work on that value" conflicts with the
  worked example's formatters holding only glue.
- The output format of reads.rule.md (x/y columns, counts.tsv) was
  overridden by BRIEF.md's format; BRIEF followed.
