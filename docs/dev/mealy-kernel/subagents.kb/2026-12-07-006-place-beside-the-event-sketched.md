---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md # the Lean rules there do not apply to this unit
  - /spec/README.md # "Events and sources", "Mealy machines and subscriptions", "Composition", "The pump", "The host"
  - /python/tea/par.py
  - /python/tea/run.py
  - /python/tea/pump.py
  - /python/tea/host.py
  - /python/tea/machine.py
  - /python/tea/par_test.py
  - /python/tea/host_test.py
  - /python/canvas.py
  - /python/ask.py
---

# Sketch: the place beside the event, not inside it

**Parent:** [the kernel session's sub-agent units](../subagents.md)

## Problem Statement

A design sketch, in scratch, to measure a proposal. Nothing under `/python/`
changes: copy it and `/spec/` first
(`mkdir -p trash/017 && git archive HEAD python spec | tar -x -C trash/017/`
from the repo root; record `git rev-parse --short HEAD`), work in
`/trash/017/python/`, and run the checks with the tools in `/python/.venv/bin/`
from there. `git init` the copy and commit it before you change anything, so
each step below is a commit whose diff can be counted.

Today an event that follows a part's cause is wrapped in the part's place
(`First(Doubled(5, 10))`) and put in the one queue of events, and a placed
subscription (`InPlace`, `Placing`) unwraps it. The proposal: an event is never
wrapped. Where it is for is held beside it.

**Step 1, the address.**

- An address is a tuple of place classes, `(First,)`, `(Second, First)`; `()` is
  a program's own level. An event is given with an address, or with none: none
  means the world's, for every subscription.
- The address of a held subscription: of `InPlace(place, s)` it is
  `(place, *address of s)`; of any other subscription, `()`.
- `Run.step` takes the event and whom it is for. It steps the machine of a held
  subscription only if the event is for everyone or its address equals the
  subscription's, exactly. Everything else in it is unchanged.
- `InPlace`'s machine no longer looks at the event: it steps its subscription's
  machine at the event as it is, and places the messages. `Placing`'s unwrapping
  goes.
- `Par` is unchanged: messages and causes are still `First(...)` and
  `Second(...)`, typed as now.
- A `Performer` performs a placed cause as the cause it places, as now, and what
  its module gives through the `give` handed with it is given with the address
  the cause's places spell, unwrapped.
- The pump's queue holds each event with whom it is for. `Host.give` takes an
  optional address, so an arena addresses a part by
  `host.give(event, to=(First,))`. A reading is given for everyone; the
  assertion in `Host.read` that a reading is in no place goes, as none can be.

Make pyright, ruff and pytest pass, changing tests only where they state the old
wrapping of events, and say which. `canvas.py` and `ask.py` should not need to
change; say if they do.

**Step 2, a machine is stepped only at its sources' events.** In `Run.step`,
step a held subscription's machine only at an event that is an instance of one
of its `sources`. Same checks.

**Report**, for each step: lines added and removed outside tests, per file
(`git diff --stat`); which tests changed and why; whether `python traces.py`
writes the traces byte-identical to `/spec/*/traces/`; and whether these now
hold with no rule or assertion, each with the test that shows it:

1. A parent written by hand that holds a `Par` of two askers and itself causes
   `Double(n)` is alone given its `Doubled`: the askers' totals stay 0. (A test
   of the present behaviour, where they total 24, is
   `docs/tea-run.par_run_test.py` in this directory,
   `DescribeResultBeneathCause`.)
2. `Each(First)` gives nothing at any event.
3. `Sampled(Time, at=Tick)`, alone and in a place, gives the same at a stream as
   at its thinning, where the thinning rule is the plain one (keep every event
   not of the class `Time`, and of those at least the latest before each `Tick`)
   and events addressed elsewhere are in the stream.

Also say what got harder to write, and anything the type checker could not be
made to accept without an ignore.

**Checks:** basedpyright or pyright, ruff, pytest, as `/python/` runs them (see
its `pyproject.toml`); `git status --short python/ spec/` in the real repository
shows nothing of yours.

**Scope (only these files):** `/trash/017/**`; this file's sections below.
Nothing is committed to the real repository but this file.

## Steps

## Decisions

## Open Questions

## Final report
