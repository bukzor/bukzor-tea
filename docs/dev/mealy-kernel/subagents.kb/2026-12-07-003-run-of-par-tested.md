---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md # the Lean rules there do not apply to this unit
  - /python/tea/par.py
  - /python/tea/run.py
  - /python/tea/loop.py
  - /python/tea/machine.py
  - /python/tea/host.py
  - /python/tea/run_test.py # how a run is tested with no host
  - /python/tea/par_test.py
  - /python/ask.py
---

# Test the run of a `Par` against its parts' runs

**Parent:** [the kernel session's sub-agent units](../subagents.md)

## Problem Statement

The kernel session claims two things about `/python/tea/` by reading it. Test
both, in scratch, and report what the tests show. Either claim may be false: a
failing test with a small counterexample is a good result. Change nothing under
`/python/`: copy it first (`git archive HEAD python | tar -x -C trash/015/` from
the repo root, and record `git rev-parse --short HEAD`), work in
`/trash/015/python/`, and run with `/python/.venv/bin/python -m pytest` from
there.

**Claim 1, the run of a `Par` is its parts' runs side by side.** For tea
machines `a` and `b` and any list of events, stepping `begin(Par(a, b))` through
the events gives the same as stepping `begin(a)` and `begin(b)` each through its
share of them, merged:

- An event's share: `First(x)` is `x` for `a` and nothing for `b`; `Second(x)`
  is `x` for `b` and nothing for `a`; an event in no place is itself for both.
  At "nothing" a part's run does not step.
- Merged: keep each part's latest subscriptions and view, starting from
  `begin`'s first outputs. At an event, take `a`'s outputs in order, then `b`'s.
  For each output of `a`, the `Par`'s output is: its causes each in `First`;
  `a`'s subscriptions each as `InPlace(First, s)` followed by `b`'s latest each
  as `InPlace(Second, s)`; and the pair of views. Likewise for `b`. Compare
  causes and subscriptions as lists (a part may give a tuple where `Par` gives a
  list).
- The first outputs correspond the same way.

Write `merged_runs(a, b, events)` to that description and a test that it equals
the outputs of `Par(a, b)`'s run, on generated event lists (a seeded
`random.Random`, a few hundred lists of up to 8 events; no new dependency). Use
parts that exercise the run: at least `ask.Asker` twice, and a part you write
whose subscriptions change with its state, so that subscriptions are dropped and
taken up mid-event, and a part that holds two subscriptions giving equal
messages. Events: placed and unplaced, nested one level where a part is itself a
`Par`.

**Claim 2, a result reaches every part beneath the place of its cause.** A
parent written by hand that holds a `Par` of two `Asker`s (as
`/python/canvas.py` holds its `Par`) and itself causes `Double(n)`, unplaced, is
run on a `Host` with the doubler. The claim: both askers are given the parent's
`Doubled`, and count it in their totals, though neither caused it. Write that
parent and a test that shows what each asker totals.

Report, for each claim: holds or fails, the test's name, and for a failure the
smallest case you found.

**Checks:** pytest on your scratch tests passes or fails as reported;
`git status --short python/` shows nothing of yours.

**Scope (only these files):** `/trash/015/**` except `RunCheck.lean`, which is
another unit's; this file's sections below. Nothing is committed but this file.

## Steps

## Decisions

## Open Questions

## Final report
