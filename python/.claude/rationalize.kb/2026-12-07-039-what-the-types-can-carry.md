---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings of 2026-12-07, the last block
  - python/.claude/rationalize.kb/2026-12-07-038-a-pump-that-failed-says-so.md # its Final report's list, and its Open Questions
  - python/.claude/todo.md # the item "A host is checked to have a performer for each class of cause"
  - python/tea/host.py
  - python/tea/machine.py
  - python/tea/trace.py
  - python/tea/testing.py
  - python/traces.py
  - spec/README.md # The host
---

# What the types can carry, they carry

**Parent:** [the plan](../rationalize.md) (thirty-ninth)

## Problem Statement

> [!@bukzor] 2026-12-07: "an assertionerror that could/should be a
> typechecking error 'should' be counted as a poor-typing defect. as
> mentioned, ideally we have no need for asssertions, but given we don't
> have dependent types i don't know that's feasible."

And, of the prior art's principles: honor them "especially where it move
runtime indeterminism to type-checks" (the owner, the same day).

Unit 038 sorted every assertion outside the tests. Three it called bounds
the types could carry. Type each, so that the checker refuses what the
assertion caught, and delete the assertion. Probe each in `trash/039/`
first; take one only if the typed form reads at least as well to a host's
or a program's author as what it replaces, and say plainly of any you
leave why Python's types cannot carry it at a fair price.

1. **The performers' `isinstance` assertions** (`host.py`). 038 judged
   about ten lines.
2. **A cause nobody performs** (`host.py`): the owner's own item. 038
   judged it not typeable without one exhaustive `match` per host. Before
   accepting that, probe this (the coordinator's sketch, untested): let a
   performer's type carry the class it performs, covariantly, so that a
   tuple of performers has the type of a performer of the union of their
   classes, `P`; and let `Host` take a program that causes no more than
   `P` less `Hold` and `Show` (a machine is covariant in what it causes).
   Then a host handed modules that leave a cause of its program unperformed
   does not type-check, extra modules are allowed, and hosts stay modular
   and program-free. The checker's inference for a tuple of unlike
   performers is the doubtful step: find out what pyright does, and what
   an author must write when it needs help. If it works, the run-time
   check stays only for what the types still cannot see (say what), or
   goes. Show the refusal as a test the suite runs (a file pyright is
   expected to fail on, checked by its message, or the project's existing
   way if it has one).
3. **`replay`'s check of what `update` returns** (`trace.py`). 038 priced
   it at a guard per program. Probe; this is the one most likely to cost
   more than it carries.

Then one fault 038 left open, as it is a few lines in the same function: a
reader that raises at a `give` leaves earlier readers' readings queued
without their event. Gather a give's readings before appending any; a test.

Not here: the drain guard's thread safety (say in the spec, in a sentence,
that a pump is given events from one thread, if it does not say so); a
record of the raising call for replay.

Commits that each pass the checks, one per numbered item taken. The record
last, with the three verdicts, and whatever kind-2 assertions remain.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/039/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
