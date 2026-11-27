---
label: LINE_BUDGET
standing: open
why:
  - ../python-implementation.md
---

# What does the spec's line budget count, and is it one number for both languages?

The spec's Q1 asks for "one file, zero runtime dependencies, under a line
budget (target: 200 lines)". It does not say which lines count. The
spikes counted three different ways, so their figures were never
comparable, and a Python core is longer than a TypeScript one however it
is counted. Measured [side by side][counts], the cores run from 133 to 259
lines depending on the rule.

| | [Formatted lines][fl] | [Non-blank lines][nb] | [A number per language][pl] |
|---|---|---|---|
| Counts blank and comment lines | yes | no | one of the two |
| TypeScript loop alone, 153 / 133 | under 200 | under 200 | under its number |
| TypeScript Elm-style core, 259 / 224 | over | over | depends on the number |
| TypeScript constructor-tag core, 242 / 188 | over | under | depends on the number |
| Python loop, 227 / 183 | over | under | depends on the number |
| Moves with formatter settings | yes | much less | as the rule it adopts |
| A comment costs nothing | no | yes | as the rule it adopts |

The cores in the table are not like for like (the loop alone has no
routing types, the Python loop has fail-stop that no TypeScript core
has), and none is a complete core. So the table says which budgets are
live, not which cores meet them.

No front-runner: the evidence does not separate the candidates. What
would produce one is a complete core in one design and one language,
runtime and types together, counted under each rule; none has been built.

## Ruling

[counts]: ../findings.kb/core-line-counts.md
[fl]: line-budget.kb/formatted-lines.md
[nb]: line-budget.kb/non-blank-lines.md
[pl]: line-budget.kb/per-language-budget.md
