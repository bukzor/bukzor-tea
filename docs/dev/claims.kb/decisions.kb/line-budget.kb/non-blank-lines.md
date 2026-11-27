---
label: LINE_BUDGET_NON_BLANK
standing: agent
why:
  - ../../findings.kb/core-line-counts.md
---

# The budget counts the formatted core's non-blank, non-comment lines

The core file is formatted, then blank lines and comment lines are not
counted, against one number for both languages. A docstring is a comment
for this count. The number is raised above 200: the complete cores are
213 (TypeScript) and 215 (Python, without its 24 docstring lines), so any
figure from 215 up holds both ([counts][counts]).

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps: one number and one rule for both languages. The formatter's
blank-line rules stop mattering, which is the whole gap between the
languages: counted this way the two complete cores differ by two lines.

What it costs:

- 200 itself is not reachable: both complete cores are over it, by 13 and
  15 lines. The budget is raised or the cores are cut by a few percent.
- The docstring rule carries the result. If a docstring counts against the
  budget, the Python core is 239, 12 percent over TypeScript's 213, and one
  number holds both only at 239 or more.
- A budget that comments do not count against invites bare code, which is
  a cost to the readers the spec serves. A docstring that is not counted
  invites moving code into prose.
- The declared-children combinator is outside the core and outside the
  budget (145 lines in TypeScript, 120 in Python).

What it would change in `SPEC.md` if chosen: Q1 says "under a line budget
(target: N non-blank, non-comment lines after formatting, a docstring
counting as a comment)", with N the figure the user rules.

[counts]: ../../findings.kb/core-line-counts.md
