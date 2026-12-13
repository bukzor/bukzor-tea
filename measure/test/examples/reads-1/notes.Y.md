# Counter Y: judgment calls

General
- Structure and untold: counted only where the sides differ, as those rules say. Reads: whole counts per reader, except pair `with-or-without-composer--library`, where every reader's reading is identical on both sides and is left out (0/0).
- Reads, facts: every bare non-trivial number in a piece a reader reads (rates, fees, thresholds, results) counted 1 as "a bare rate / number standing for a case". This mostly cancels; it does not cancel in pair `two-functions-or-one-with-flag--library`.

Pair `two-functions-or-one-with-flag--library` (library)
- choices, b: `postage(..., parcel)` takes a selecting flag, but no call site is in the package; callers not shown are not counted: 0.
- jobs, b: both arms work on `grams`, so one job (the flag only selects): 0.
- reads: `letter` and `parcel` differ only in constants, so by the reads rule they are one job, one reader. a: enters `letter` (1 part, 1 piece, 2 facts: 50, 2) = 4; does not read `parcel`, as nothing calls it. b: enters `postage` (1 part, 2 arms, 4 facts) = 7. Alternative (two jobs, letter and parcel): a 8, b 14.

Pair `with-or-without-composer--library` (library)
- jobs, b: `schedule` adds fixed text " L" to water's result and " h" to light's; the structure rule makes fixed text work on that value, so `schedule` holds two jobs joined by glue: 1.
- reads: water and light readers enter `water` / `light` on both sides (fewest other jobs; `schedule` has two); identical readings left out: 0/0.

Pair `four-steps-whole-or-split--whole-codebase` (whole codebase)
- jobs and reads: the four stages form a chain where each tests what the previous computed, so one job (structure finds one in b; "one job wherever it runs" carries it to a). One reader. Alternative: four stage jobs, four readers: a 48, b 84.
- reads, a: enters `firing` (1, and 1 for holding no piece of its own), reads 4 names, follows all 4 since the job runs in each (4 x (1 part + 2 arms) = 12), 12 bare-number facts = 30. b: `firing` 1 part + 8 arms + 12 facts = 21.
- a's `firing` passing results into calls that test them: treated as calls, not a part of its own work; counted as glue-only (1).

Pair `named-or-bare--1-site--library` (library)
- untold, a: bare 0.`all-lists-three-or-one--library` rate: 1. b: `COMMISSION_RATE` named: 0.
- reads: a 1 part + 1 piece + 1 fact = 3; b 1 part + 1 piece + 1 name, not followed = 3 (as the rule's VAT_RATE example).

Pair `all-lists-three-or-one--library` (library)
- only `__all__` differs. jobs: `penalty`'s sum is glue: 0 both.
- reads, a: only `penalty` is public; each reader enters it (2, glue only), reads 2 names, follows its own (1 + 2 arms), 3 facts = 10; x2 = 20. b: each enters its own function (1 + 2 arms + 3 facts) = 6; x2 = 12.

Pair `bundle-or-split--3-users-need-both--library` (library)
- jobs, b: `portion` computes cups from millilitres and the caption from name and returns them as a tuple: two jobs and glue: 1. Formatters on both sides: fixed text on the cups value is cups-job work; placing the heading is glue: one job each, 0.
- untold, b: `amount, caption = portion(...)` at three sites, positions unnamed (the annotation gives types, not meanings): counted once per unpacking site: 3. Per position would be 6.
- untold: 249 and 250 are identical on both sides: cancel.
- reads: jobs cups and heading. b's public parts all do both jobs (formatters call `portion`): tie on fewest other jobs; entered `portion` for both readers. b: each reader 1 part + 2 pieces + 2 facts (249, 250, read because a piece cannot be skipped) = 5; x2 = 10. a: cups reader enters `cups` (1 + 1 piece + 2 facts) = 4; heading reader enters `heading` (1 + 1) = 2; = 6. Tuple positions not counted for readers entering `portion`, since they need not trace the use. Had the tie gone to a formatter, b's readers would pay more (name, follow, tuple positions).
