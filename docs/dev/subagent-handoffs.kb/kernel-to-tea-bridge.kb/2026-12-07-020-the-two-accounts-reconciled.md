---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - 2026-12-07-018-the-python-formalized-from-its-code.md
  - 2026-12-07-019-the-design-formalized-from-its-intent.md
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/formalization.kb/CLAUDE.md
  - docs/dev/formalization.kb/from-the-code.md # read both accounts whole before any source
  - docs/dev/formalization.kb/from-the-intent.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-018-the-python-formalized-from-its-code.md # what that agent could and could not open; its Final report
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-019-the-design-formalized-from-its-intent.md # the same
  - python/ # the code and its tests: the first account's evidence
  - spec/ # the second account's evidence, with the two below
  - python/.claude/rationalize.md # "The owner's rulings, 2026-12-06" and "Vetoable, not waiting"
  - docs/dev/mealy-kernel/Mealy/ # Machine.lean, Equiv.lean, MachineLaws.lean first
  - docs/dev/mealy-kernel/docs/ # tea-par.md, tea-run.md, tea-thinning.md, tea-places.md: what the kernel session proved of the Python, which neither account opened
  - docs/dev/claims.kb/generalized-mvc.md # CARES, COMPOSE_OPERATION and what is under it, PYTHON_PRICE, PLACE_BESIDE, VIEW_INPUTS_UNPLACED
  - python/.claude/rationalize.kb/2026-12-07-057-counter-plus-http.md # Open Questions: what Elm's counter and HTTP example found, built while the two accounts were written
---

# The two accounts reconciled into one

**Parent:** [the bridge plan][plan]

## Problem Statement

Two agents each wrote a formal account of the design, at once and blind to
each other: one from the Python's code and tests alone, the other from the
owner's words, `/spec/` and the kernel's `Mealy/` alone. The plan's section
"The formalization at the handover" says why. Reconcile them into one account,
`docs/dev/formalization.md`, which the ledger, the Lean and the TypeScript are
then rewritten from. The owner's measure of it: "formalism is rigorous and
simple, implementation is useful and usable."

Read both accounts whole before you open any source, and sort every claim of
either:

- Both make it. It stands on two kinds of evidence. Where they state it
  differently, the difference is the finding: open the sources and say which
  is right.
- Only the code's account makes it. Either the spec is silent on something
  the design needs, or the code holds an accident. Say which, and why.
- Only the intent's account makes it. Either the code falls short, or the
  spec says more than the owner asked. Show a shortfall by a script under
  `trash/bridge-020/` that prints the difference.

Neither account opened the kernel session's four notes, which hold what is
proved of the Python and by which scratch Lean file. Check each account's
laws against them, and rerun each scratch file a law's "proved" rests on (the
note says how).

Then write the one account, as a claim ledger (`Skill(llm-claims)`, with
`Skill(formalize)` for its bar), nested by theory:

1. The things and the operations, each as a set or a function with its
   signature, and each stated over the kernel's `Machine` where it is one of
   the kernel's operations.
2. The laws, each in full with its premises and its standing: proved (the
   theorem, by file and name), tested (the test, by name), a premise nothing
   checks, or owed.
3. What is undetermined, and whether a binding must be told.
4. What is not simple, most costly first: each statement made by cases,
   conditions or exceptions, with the simpler statement there would be and
   what it would cost the Python.
5. How an event reaches its part. Two things are open: whether an event's
   place is held beside it (the ledger's PLACE_BESIDE; the kernel's
   `tea-places.md`), and that an input a part's view names is not placed at
   all (VIEW_INPUTS_UNPLACED). Say which claims of 1 to 4 each bears on, and
   what law would cover a view's inputs. The Python's session chooses from
   this section before anything is ported, so state it as evidence and give
   your recommendation as your own.

Write the mathematics in plain text, not in Lean and not in Python. The owner
reads Python fluently and does not read Lean. At most 400 lines.

What you find wrong outside your scope goes in the Final report, sorted by
whose it is: the Python's session (a fault in the code; a sentence of the
spec that is false, or silent where the design needs it), the kernel session
(a law to prove, or one proved only in scratch), the coordinator (a claim of
the ledger this contradicts).

**Checks:** every claim of either account is accounted for, and the Final
report gives the count of each kind. Every fault claimed of the code has a
script under `trash/bridge-020/` that shows it. From `python/`,
`uv run basedpyright && uv run pytest -q` pass as you found them, and nothing
under `docs/dev/mealy-kernel/` is changed.

**Scope (only these files):** `docs/dev/formalization.md`; `trash/bridge-020/**`
(untracked); this file's sections below. The two accounts are frozen.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
