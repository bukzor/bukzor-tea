---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md
  - spec/README.md
  - spec/canvas/README.md
  - spec/ask/README.md
  - spikes/integrated-python/README.md # an earlier loop: tooling and lessons, not the design
---

# `/python/`: the binding the owner reads, and its replay harness

**Parent:** [the bridge plan][plan] (wave 2)

## Problem Statement

Implement `/spec/` in Python: the data, a program, the loop's `start` and
`step`, a pump, the two example programs, and a harness that replays every file
under `spec/*/traces/` by the spec's procedure.

This is the implementation the owner reads to decide whether they believe the
spec. They read Python fluently and no Lean, and have not yet reviewed the
spec, so this code is likely their first close look at the design. Write it to
be read top to bottom by someone holding `spec/README.md` beside it: the same
names, the same order, the four steps of `step` visible as four steps. Where
readable and clever part ways, readable wins. The second reader is the
TypeScript binding's author, working in parallel, who cannot see your code;
you agree only through the spec and its traces.

The spec governs. `spikes/integrated-python/` is a loop built for an earlier
design: take its tooling (`uv`, strict `pyright`, `ruff`, `pytest`) and
whatever it learned, and do not port its shape. The spikes stay untouched.

The pump has no traces to answer to, so keep it the smallest thing that follows
the spec's four rules, with a test or two that runs each example through it
with fake interpreters and reconcilers. The canvas's real page is TypeScript's,
in a later wave.

Where the spec is silent, ambiguous or wrong, that is this unit's most valuable
finding: say so in Open Questions, with what you chose. Do not edit `/spec/`.

**Checks:** the harness passes on every trace, and fails with the spec's report
on a trace you corrupt by hand; `pyright` strict and `ruff` are clean.

**Scope (only these files):** `/python/` (new), and this file's sections below.

## Steps

- [x] `python/` project: `uv`, strict `pyright`, `ruff`, `pytest`
- [x] `tea.py`: Data and its equality, a program, the loop's `start` and `step`
- [x] `canvas.py`, `ask.py`: the two example programs
- [x] `replay.py`: the harness, and a test that replays every trace and a
      corrupted one
- [x] `pump.py`: the pump, and a test running each example through it
- [x] checks clean; record and report

## Decisions

- Flat modules with absolute imports, as in the spike: nothing to install, and
  `tea.py` reads in the spec's section order.
- A frozen dataclass's collections are `Sequence` and `Mapping`, not the spec's
  `list` and `dict`, so frozen means immutable and `update` may return a tuple.
  `Data` keeps `list` and `dict`.
- The harness writes each `Sent` as `{"tag", "reply", "request"}` before
  comparing; the spec implies this encoding and does not state it. A malformed
  line raises, not the spec's report: form is `spec/validate-trace.py`'s check.
- The pump reconciles after every call, so it never uses its licence to skip,
  and it performs a call's commands before reconciling (see Open Questions).
- Accepted: Python's `int()` pattern matches `bool`, so `ask.update` given
  `Msg("/ask", true)` sends `{"double": true}` where the spec says it ignores
  the message. No trace holds such a message, and a guard on every pattern
  costs the reader more than it buys.

## Open Questions

- FAIL_POLICY. The spec says the pump keeps it, but the pump's four rules never
  state it, and "level-outputs are withdrawn" names no operation a reconciler
  has. I chose nothing beyond the rules: an exception from `update` leaves
  `drain` with the `Loop` at its last good state, and the queue is kept. The
  spec needs a fifth rule, or the claim struck.
- "An interpreter for each kind of request": the spec defines no kind of a
  request. I chose one interpreter that receives every request and tells them
  apart itself; the spec could say "an interpreter".
- Rules 3 and 4 both act between calls, in no stated order. I perform the
  commands first, then reconcile.

## Final report

- Checks: `uv run python replay.py` replays both traces exactly. With line 12
  of the canvas trace corrupted by hand to `"time": 103`, it prints
  `line 12: view differs`, then `step: {"time": 102, ...}` and
  `trace: {"time": 103, ...}`, and exits 1. Strict `pyright`, `ruff check` and
  `ruff format --check` are clean; `pytest` has 7 passing. Each test was seen to
  fail under a mutant: host `==` for `equal`, swapped report values, replies
  queued at the head, and reconciling without comparing.
- Deviations: `Sequence` and `Mapping` (Decisions), and no fail-stop (Open
  Questions).
- Where: `python/README.md` lists the files in reading order and the checks.
- What I would remove: from the spec, "for each kind of request". For the next
  binding that mutates by hand: a same-size edit in the same second runs the
  stale `.pyc`; set `PYTHONDONTWRITEBYTECODE=1`.

[plan]: ../kernel-to-tea-bridge.md
