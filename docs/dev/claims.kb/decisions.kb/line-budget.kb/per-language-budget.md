---
label: LINE_BUDGET_PER_LANGUAGE
standing: open
why:
  - ../../findings.kb/core-line-counts.md
  - ../../python-implementation.md
---

# Each language's core has its own budget, set after its core is measured

The spec states one counting rule and a number per implementation: a
TypeScript number and a Python number, each set from that language's
complete core. The complete cores measure 266 formatted lines and 213
non-blank, non-comment lines in TypeScript, and 313 and 239 in Python
([counts][counts]), so neither language's number is 200.

What it keeps: Q1's meaning, which is "small enough to read in one
sitting", for each language, without forcing a language's idiom (Python's
mandatory vertical layout, longer type declarations) into another's
number. It fits the user's reason for Python, that the user reads it
fluently ([input][py]).

What it costs:

- The budget stops being one number, so the library's size can no longer
  be quoted as one figure.
- It buys little under the non-blank rule with docstrings as comments,
  where the two cores are 213 and 215 lines: the two numbers would
  coincide. It buys the most under the formatted-line rule, where Python
  is 18 percent over TypeScript.
- It is the easiest budget to raise whenever a core grows.

What it would change in `SPEC.md` if chosen: Q1 reads "under a line
budget: N lines for the TypeScript core and M for the Python core", with
the counting rule of one of the other two candidates stated beside it.

[counts]: ../../findings.kb/core-line-counts.md
[py]: ../../python-implementation.md
