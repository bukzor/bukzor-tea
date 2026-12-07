---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria, the owner's rulings, "For the owner"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - python/.claude/rationalize.kb/2026-12-06-017-third-review.md # the form of a review, and what the last one found
---

# A fourth review, of the Python and the spec

**Parent:** [the plan](../rationalize.md) (twenty-seventh)

## Problem Statement

Since the third review the design has changed more than in any stretch before
it (units 018 to 026): a subscription is an object and a mealy machine; the
reference is generic; the pump serves `Sampled` itself; starting is an event;
`tea.py` holds only what a program is written with; tests sit beside their
subjects; `spec/` was rewritten from the Python. Nobody has read the whole
since. You have seen none of it being made: read it cold.

Review, and change nothing but this file. Judge by the owner's standard and
rulings as `CLAUDE.md` and the plan give them:

- **The reading test**, line by line where a line fails it: quote the line,
  say what it says in English, and why that is not sense. Names, annotations,
  docstrings, module homes.
- **Simpler, not smaller.** Each piece understood alone; no piece holding a
  case for another's sake; nothing that does nothing useful. Tests count:
  1,100 of the tree's lines are tests, and some behaviours are now tested
  twice by design (026). Say whether each twin earns its place.
- **Unlike things together.** The owner asked for code of different
  properties to be separated. 026 left two known cases (`sampling.py`'s
  `match` beside its mealy machine; `monitor.py`'s `Monitor` beside `replay`
  and `Divergence`). Judge both, and find any others.
- **The spec against the Python.** Every statement in `spec/` checked against
  the file it names. A statement the Python does not bear out is a finding;
  so is a thing the Python does that the spec is silent on and a formalizer
  would need.
- **The relation's premises** (`tea/reference.py`'s docstring): are they
  true, are they all needed, and does the test exercise each?
- **The acceptance criteria:** does each still say something the code does,
  and is there code no criterion needs?

Probes go in the repository's `trash/027/`. A finding you could not make fail
is marked as such.

Report as findings, most serious first, each with the file and line, at most
100 lines in all, then: a verdict in one sentence; the findings you would not
act on, and why; and what you would hand a formalizer as it stands.

**Scope (only these files):** this file; `trash/027/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
