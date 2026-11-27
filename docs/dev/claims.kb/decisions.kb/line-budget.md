---
label: LINE_BUDGET
standing: open
why:
  - ../python-implementation.md
---

# What does the spec's line budget count, and is it one number for both languages?

The spec's Q1 asks for "one file, zero runtime dependencies, under a line
budget (target: 200 lines)". It does not say which lines count, or whether
200 is reachable. The spikes counted three different ways, so their early
figures are not comparable. A complete core exists in each
language, taking every front-runner at once, and [counted side by
side][counts] neither is under 200 by any rule: TypeScript is 266
formatted lines and 213 non-blank, non-comment lines; Python is 313 and
239. Python's 239 includes 24 docstring lines. Without them it is 215,
within two lines of TypeScript's 213. The declared-children combinator is
a further 171 and 145 (TypeScript) and 151 and 120 (Python), outside the
core.

| | [Formatted lines][fl] | [Non-blank lines][nb] | [A number per language][pl] |
|---|---|---|---|
| Counts blank and comment lines | yes | no | one of the two |
| TypeScript complete core, 266 / 213 | over 200 | over 200 | needs its own number |
| Python complete core, 313 / 239 (215 without docstrings) | over 200 | over 200, and a docstring rule decides 239 or 215 | needs its own number |
| One number that holds both cores | at least 313 | at least 215, if a docstring counts as a comment; otherwise 239 | not needed |
| Moves with formatter settings | yes | much less | as the rule it adopts |
| A comment costs nothing | no | yes | as the rule it adopts |

The incomplete cores are in [the finding][counts] and not in this
table.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend
> [the non-blank rule][nb], with a docstring counted as a comment and one
> number for both languages, raised above 200. Under that rule the two
> complete cores are the same size to within two lines (213 and 215), so
> the split that [a number per language][pl] exists to allow buys
> nothing; under the formatted-line rule the gap is 18 percent and the
> formatter's blank lines cause it. The number itself is the user's to rule: any
> figure from 215 up holds both cores, and each core would sit at its
> limit. What the rule gives up is that a budget that comments do not
> count against invites bare code. What would move this recommendation is
> a reason to count docstrings against the budget, which makes Python 12
> percent longer.

## Ruling

[counts]: ../findings.kb/core-line-counts.md
[fl]: line-budget.kb/formatted-lines.md
[nb]: line-budget.kb/non-blank-lines.md
[pl]: line-budget.kb/per-language-budget.md
