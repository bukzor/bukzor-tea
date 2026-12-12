# Counter X: judgment calls

## `whole-or-split--2x2-product--unseen-callers` (lumber)

- a, jobs: `price` holds two jobs, `unit` from `length` and `counted` from `boards`, with no common data; `unit * counted` is a product of finished results, so glue (the rule says products included). Counted 1.
- b, jobs: `unit` and `counted` are one job each; `price` is only glue. Counted 0. Moving the glue gives the same two jobs on both sides, as the rule's test requires.
- copies: each threshold and rate is stated once on each side, so 0. No selecting argument anywhere, so choices are 0.
- untold, a and b: every parameter and return is annotated. The literals 8, 9, 6, 12 and the `- 1` sit in the same places on both sides, so per "count only where the sides differ" both are 0. Counted absolutely instead, each side would carry the same untold meanings: the thresholds 8 and 12 are bare. I took 9 and 6 as named by `unit` on both sides (a variable in a, a function in b), and `1` as plainly itself. Either way the sides tie.

## `whole-or-split--2x2-sum--whole-codebase` (gym)

- a, jobs: `dues` holds two jobs, `tier` from `visits` and `joining` from `months`, joined by `+` (arithmetic on results alone, so glue). Counted 1.
- b, jobs: each part is one job; `dues` is glue. Counted 0.
- copies and choices: 0 on both sides, as in `whole-or-split--2x2-product--unseen-callers`.
- untold, a and b: identical literals on both sides, so 0 and 0 by the cancel clause. Counted absolutely, the bare threshold 12 is untold on both sides. I took 30 and 18 as named by `tier`, 15 and 0 as named by `joining`, and `months <= 1` as plainly itself (one month). Again the sides tie.

## Process

- I did not read the startup trigger bank (`llm-must-read-ls ~`) or anything else outside this directory, because the brief requires a blind count.
