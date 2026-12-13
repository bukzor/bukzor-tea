# Blind specs, a check on the 16 packet pairs' specs

The auditor (ffc5677): the specs beside the judged pairs were written by
agents who knew the verdicts, and `decision.rule.md` reads a decision's grain
from them, so the grain may carry the verdicts.

- `write/`: four of the 16 packet pairs, drawn by `secrets`, their code alone
  with sides relabelled `x`/`y` (`write.key.tsv`); a writer reading only that
  directory wrote `pair-NN/spec.md`.
- `compare/`: per pair, the code, the blind spec and the original in a drawn
  order (`compare.key.tsv`), and `decision.rule.md` (6aa3236); a third agent,
  reading only that directory, listed each spec's decisions and compared
  them: `compare/compare.md`.

Result, 2026-12-12: **all same**, 4 of 4 (`held-out/whole-or-split--3x3-chained`,
`held-out/whole-or-split--2x2-one-record`,
`premise-test/whole-or-split--2x2-sum--whole-codebase`,
`reads-1/bundle-or-split--3-users-need-both--library`). The 16 specs stand.
The 55 under `moves/` had other writers; the same check runs on a sample of
them once their specs land.
