---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read; checks pass (68); scored before (`trash/050/score-before.out`, 318).
- [x] 1: events typed `Hashable`; the assertion kept for depth; a refusal.
- [x] 2: a failed pump's host does nothing, at its first step; a test.
- [x] 3: the review's wording.
- [x] Scored after (`trash/050/compare.out`); this record.

## Decisions

- `Hashable` at every place an event reaches the host or pump: `Give`,
  `Host.give`, `Pump.append`, the queue, `take`, `Script`, and the sync
  modules' returns (`Asking`, `SyncPerformer`'s `gives`, `ask`, `read`). The
  review's four places left a sync module of `Read` free to return an
  unfrozen event as `object`; a second refusal pins it. `object` is
  `Hashable` to the checker, so causes and `Mealy.step` stay `object`.
- The assertion stays, for what an event holds; `append`'s docstring and
  the spec say which half each does.
- `Pump.refuse_if_failed`, called first by `Host.give` and by `drain`; not
  by `append`, whose only caller is the host's give, which already asked.
- The host's new test sits in `pump_test.py`, beside the failure test whose
  `FlakyScreen` it shares.

## Open Questions

- None.

## Final report

Checks: basedpyright 0, ruff clean, 69 tests pass (one new; the refusal test
now expects two more lines refused). Traces and wire unchanged. Score 318 to
325: `Pump.refuse_if_failed` +4, `host_refused.refused` +3 (scored as a
part, 049's note).

Spec: "The types cannot say so" now says the types refuse an event of a
class not hashable and the pump asserts what it holds; rule 1 likewise; the
failure paragraph says a failed pump's host's give raises before reading.
Wording, by the review's items 3-6: the world may give a placed event; the
route's missing case; a program is given messages; one reading per event
that is not a reading; `machine.py`'s two; `python/README.md`, how to run a
program.

Deviation: `Hashable` at more places than the review's four (above).
