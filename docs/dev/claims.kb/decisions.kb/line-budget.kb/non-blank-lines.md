---
label: LINE_BUDGET_NON_BLANK
standing: open
why:
  - ../../findings.kb/core-line-counts.md
---

# The budget counts the formatted core's non-blank, non-comment lines

The core file is formatted, then blank lines and comment lines are not
counted, against 200.

What it keeps: the number 200, for two of the four cores measured: the
TypeScript constructor-tag core (188) and the Python loop (183) are under
it. A formatter's blank-line rules stop mattering, which is most of the
gap between the languages ([counts][counts]).

What it costs: the Elm-style core is still over (224). Docstrings are
not comments to a line counter, so Python's count includes 15 lines of
them that the TypeScript count would have excluded; the rule has to say
whether a docstring is a comment. A budget that comments do not count
against invites bare code, which is a cost to the readers the spec
serves.

What it would change in `SPEC.md` if chosen: Q1 says "under a line budget
(target: 200 non-blank, non-comment lines after formatting)".

[counts]: ../../findings.kb/core-line-counts.md
