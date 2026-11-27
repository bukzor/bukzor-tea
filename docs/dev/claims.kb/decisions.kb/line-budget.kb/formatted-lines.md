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

What it costs: 200 is out of reach in both languages. The complete cores
are 266 (TypeScript) and 313 (Python), so one number that holds both is at
least 313, which is half again the spec's target. It also penalizes Python
for its formatter's layout: 74 of the 313 lines are blank, and Python is
18 percent over TypeScript under this rule where it is under 1 percent
over under the non-blank rule with docstrings as comments
([counts][counts]).

What it would change in `SPEC.md` if chosen: Q1 says "under a line budget
(target: N lines, as counted by the language's standard formatter, every
line)", with N raised to the figure the user rules.

[counts]: ../../findings.kb/core-line-counts.md
