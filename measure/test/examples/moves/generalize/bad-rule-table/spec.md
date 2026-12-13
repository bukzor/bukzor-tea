# Letter grades

Requirements any acceptable variant meets, whatever its internals.

- **R1 Bands.** `grade(score)` for an integer score gives `A` at 90 and above,
  `B` from 80, `C` from 70, `D` from 60, and `F` below 60. Each lower bound
  belongs to its own band: 90 is `A`, 89 is `B`.
- **R2 Ends.** There is no upper or lower limit: 100 and more are `A`; 0 and
  negative scores are `F`.

## Where the sides differ

- before: the bands are branches of `grade`; nothing else is exposed.
- after: the bands are a table `RULES` of `(test, letter)` pairs, in order
  `A, B, C, D, F`, whose last test accepts every score; `grade` gives the
  letter of the first test that accepts.
