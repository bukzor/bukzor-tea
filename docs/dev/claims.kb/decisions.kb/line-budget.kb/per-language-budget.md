---
label: LINE_BUDGET_PER_LANGUAGE
standing: open
why:
  - ../../findings.kb/core-line-counts.md
  - ../../python-implementation.md
---

# Each language's core has its own budget, set after its core is measured

The spec states one counting rule and one number per implementation: 200
stays for TypeScript, and the Python implementation names its own,
chosen after its complete core exists.

What it keeps: Q1's meaning, which is "small enough to read in one
sitting", for each language, without forcing a language's idiom (Python's
mandatory vertical layout, longer type declarations) into another's
number. It fits the user's reason for Python, that the user reads it
fluently ([input][py]).

What it costs: the budget stops being one number, so the library's size
can no longer be quoted as one figure, and the Python number is a guess
until the core is built (the best present figure is 227 formatted lines
for the loop alone, with its routing types additional, [counts][counts]).
It is also the easiest budget to raise whenever a core grows.

What it would change in `SPEC.md` if chosen: Q1 reads "under a line
budget: 200 lines for the TypeScript core; the Python budget is set when
its core is complete", with the counting rule of one of the other two
candidates stated beside it.

[counts]: ../../findings.kb/core-line-counts.md
[py]: ../../python-implementation.md
