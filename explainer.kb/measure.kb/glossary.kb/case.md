---
term: case
formal: [case, paths, CASES]
checked-at: 0ea00da
cites:
  - measure/formalization.md#CASES
  - measure/formalization.moves-derived.md
---

# Case

One of the situations a piece of code tells apart: each way through an
`if`, each kind a `match` separates. Cases multiply where two rules are
tangled together in one piece of code (2 by 3 makes 6) and add where the
rules stand apart (2 and 3 make 5). The scorer's count of them is its
"paths".
