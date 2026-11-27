---
label: LINE_BUDGET_FORMATTED
standing: open
why:
  - ../../findings.kb/core-line-counts.md
---

# The budget counts every line of the core after a named formatter runs

The core file is formatted with a named formatter (Prettier for
TypeScript, `ruff format` for Python) and every line counts, blank and
comment lines included, against 200.

What it keeps: the simplest rule to check (`wc -l` after formatting), and
one that no style of commenting or spacing can game.

What it costs: 200 is out of reach in both languages. Of the cores
measured, only the TypeScript loop without public types is under it
(153); with types and `run` the TypeScript cores are 242 and 259, and
the Python loop is 227 ([counts][counts]). The budget would have to be
raised, or the cores cut by a quarter. It also penalizes Python for its
formatter's mandatory blank lines (44 in its 227).

What it would change in `SPEC.md` if chosen: Q1 says "under a line budget
(target: 200 lines, as counted by the language's standard formatter,
every line)", and the number is raised or the claim of reachability is
dropped.

[counts]: ../../findings.kb/core-line-counts.md
