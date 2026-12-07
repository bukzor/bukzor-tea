---
managed-by: Skill(llm-subtask)
status: done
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

- [x] The review's unit, with a probe for a type (`trash/052/by_type.*`).
- [x] The kernel's step: built and scored, not landed (Open Questions 1).
- [x] The review's five, by hand; scores (`trash/052/score-*.out`); record.

## Decisions

- No type: a deprecated overload refuses a place class (basedpyright reports
  it), at an overloaded constructor on each of `Each`, `Sampled` (two
  fields), `Performer`; nothing refuses `Result[int]`, which pyright reads as
  `type[Result[int]]`. The assertion is needed for the generic anyway and
  covers both, so the overloads are not a fair price.
- `Placed` lives in `machine.py`, beside `Source`, whose docstring already
  defined an event of a source through places: no cycle, and `par.py` keeps
  `First` and `Second`.
- The assertion refuses only what `type[...]` cannot say (a subscripted
  generic, a place class), not "is a class": a trace read back holds a
  class as its name, a string (`wire.py`), and asserting "a class" broke
  replay of all four traces.
- The unit's spec sentences went with its commit, so each commit is true.

## Open Questions

1. **The second step needs the run to look through places.** The kernel's
   six lines hold after its first step, where no event is wrapped. Today a
   part's events are `First(...)`, so "step only at an event of a source"
   must unwrap: `is_of(event, sources)` in `machine.py` (7 lines), and
   `run.py` calls it. `run.py`'s text names no place, but its rule then
   reads through places, which is what the brief says to stop at. Built:
   72 pass, no test changed, traces identical, score +6 (`Run.step` 9 to
   12, `is_of` 3). No arrangement avoids it short of the first step (a
   per-subscription predicate moves the premise, not retires it). Land it
   with `git apply trash/052/second-step.patch`, plus a sentence in the
   spec's rule 2, if the coordinator reads it as not teaching the run.
2. Criterion 4 (`rationalize.md`, the coordinator's): "the checker refuses
   a host that leaves a cause unperformed" is now true with "or its
   performer is refused as it is made" (a place class).

## Final report

Checks: pyright 0, ruff, format, 72 passed. Traces and wire unchanged.
Score 325 to 336 (+11, the four assertion sites). The review's probes now
raise `AssertionError` naming the class. Deviation: the kernel's step is not
landed (Open Questions 1).

Sentences about a law or a premise, old, then new:

- Spec, events and sources: "a source is never one: `Each(First)` gives at
  `First(Doubled(5, 10))`, an event of none of its sources" / "a place
  class is refused as it is named, and so is a subscripted generic
  (`Result[int]`) ... the type `type[...]` says neither". `Source`'s
  docstring likewise.
- Spec, composition: "so it refuses a host that leaves a part's cause
  unperformed." / the same, then "; a performer of a place class ... is
  refused as it is made".
- Owed 2: "gives what `machine` gives, monitored or not;" / "..., monitored
  or not, of a sink that returns;".
- Monitors (new): a raising sink fails the call; within a run a name is one
  monitor's.
- `Hold`, spec host: "a source looks for its own class among them" / "for
  each class its events are of, its own or one above it".
