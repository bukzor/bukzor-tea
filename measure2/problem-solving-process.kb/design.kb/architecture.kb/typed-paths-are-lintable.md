---
label: TYPED_PATHS_LINT
standing: agent
why:
  - typed-directories.md
  - questions-and-answers-alternate.md
---

# With typed prefixes, the alternation is checked by a glob

Every legal path alternates question and answer, so one pattern finds
a misplaced directory, and a query for all questions is a glob.

A path that begins a command line with `a=` is read by the shell as an
assignment: a check is run with a leading dot-slash. As an argument the names need
no quoting.
