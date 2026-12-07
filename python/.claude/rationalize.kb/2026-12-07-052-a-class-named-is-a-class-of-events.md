---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, 2026-12-07: the three kinds of failure
  - python/.claude/rationalize.kb/2026-12-07-051-twelfth-review.md # its Final report, all of it
  - trash/051/ # the review's probes, each with its output
  - docs/dev/mealy-kernel/docs/tea-places.md # the kernel session's note: its "second step, six lines", and its table of premises; read only
  - docs/dev/mealy-kernel/docs/tea-places.sketch.patch # the sketch: take from it only the second step; read only
  - python/tea/ # machine.py, sampling.py, par.py, host.py, run.py, monitor.py, wire.py
  - spec/README.md
  - python/README.md
  - measure/README.md # read only
---

# A class named is a class of events; a machine is stepped at its sources' events

**Parent:** [the plan](../rationalize.md) (fifty-second)

## Problem Statement

Two inputs, kept apart until both were in: the twelfth review (051), and
the kernel session's note on placement (`tea-places.md`).

**From the review, its unit.** A class named where the program runs is
tested with `isinstance`: a subscription's source, a `Sampled`'s `at`, a
performer's class. Typed `type[...]`, the checker accepts a place class or
a subscripted generic there. A performer of `tea.First` performs nothing,
silently; `tea.Each(Result[int])` raises `TypeError` from a step stated to
be total. Refuse both where the class is named, by the owner's three kinds:
by type if a type can say it at a fair price (probe; the review found none
for "not a place class"), else one assertion that names the class and says
what to write instead. Unit 048 left "a source is never a place class" a
sentence because asserting it in `Each` would make `machine` import `par`:
find the arrangement with no cycle (where a place's base class lives is
yours to settle), or say why none is better than the sentence. Tests, and
the spec's sentences and criterion 4's claim made true.

**From the kernel's note, its second step only.** Step a subscription's
machine only at an event of one of its sources. Then "at an event of none
of its sources it gives nothing and keeps its state" cannot be broken, and
a subscription that names its sources wrongly starves in every test, not
only on a host that reads lazily. The kernel reports six lines and no test
changed. State it in the spec as what the run does, and drop the premise
from wherever it is still asked of an author. If it needs `run.py` to learn
anything of places it does not know today, stop and say so in Open
Questions: the coordinator declined the note's first step (an address
beside the event) for now because it teaches the run about places.

**By hand, from the review**, each of its five: the `Hold` wording and
subclasses; two monitors of one name; the owed item true only of a sink
that does not raise; `wire.py`'s message that names no module; the README
and `host.give`.

The traces under `spec/` should not change. Score `python/tea` before and
after; if the second step scores worse, say by how much and what the reader
gets for it.

Commits that each pass the checks: the review's unit, the kernel's step,
the sentences. The record last. Do not push. In the Final report: every
sentence about a law or a premise that you changed, old beside new.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/052/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
