---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, 2026-12-07: the three kinds of failure
  - python/.claude/rationalize.kb/2026-12-07-049-eleventh-review.md # its Final report, all of it
  - trash/049/ # the review's probes, each with its output
  - python/tea/ # host.py, pump.py, machine.py, testing.py
  - spec/README.md
  - python/README.md
---

# An event is hashable, by type; a failed pump's host does nothing

**Parent:** [the plan](../rationalize.md) (fiftieth)

## Problem Statement

The eleventh review (049) found one small unit's worth and some wording.
Do all of it, by its Final report.

1. Events are typed `object` where a host and a pump take them, so an event
   class written without `frozen=True` passes the checker and fails only at
   the pump's assertion. The owner: "an assertionerror that could/should be
   a typechecking error 'should' be counted as a poor-typing defect." Type
   them so the checker refuses it (the review tried `Hashable` at four
   places on a copy and kept 0 errors). Then say exactly what the assertion
   still catches that the type does not (a frozen dataclass holding a list
   is `Hashable` to the checker), keep it for that alone, and make the
   spec's "The types cannot say so" say what is true: what the type says,
   and what is left to the assertion. A refusal test in the style of
   `tea/host_refused.py`, or in it.
2. Once the pump has failed, a give to its host still asks the world's
   readers and queues every event before `Failed` is raised. The owner's
   ruling is that a failed pump takes nothing more: make that true of the
   host's give too, at its first step. A test.
3. The review's wording, each item: the world may give an event in a place;
   the missing case at the spec's lines it names; the two other spec
   sentences; `machine.py`'s; and a line in `python/README.md` on how to
   run a program.

The traces under `spec/` should not change. Score `python/tea` before and
after. Commits that each pass the checks: 1 and 2 each alone, then the
wording. The record last. Do not push.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/050/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
