---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings: no `start` beside `step`; starting as an event
  - python/tea/machine.py
  - python/tea/loop.py # UNSTARTED, and what `step` does with it
  - python/tea/pump.py
  - python/tea/reference.py
  - python/tea/monitor.py
  - python/ask.py # causes at `init`
  - python/canvas.py
  - python/README.md
---

# Starting is an event

**Parent:** [the plan](../rationalize.md) (twenty-third)

## Problem Statement

A mealy machine has a first state and nothing else. A tea machine's `init`
also causes things, and `tea.loop.UNSTARTED` exists only so that the loop can
fit that in: a second place where things are caused, and a state that is not
the program's. The owner rejected a `start` beside `step` ("It seems to me it
can't be minimal"), and agreed that this differs from it ("I do agree, yes"):
it removes a case where that added one.

- `init` gives a state, and causes nothing.
- A program that does something when it starts subscribes to an event that
  says so, as it subscribes to any other, and causes what it causes in
  `update`. A host gives that event once, first. Name it where a program
  reads it (`tea.Each(tea.Started)` is a placeholder).
- `UNSTARTED` goes, with whatever in `step`, the pump, the reference and the
  monitor exists for it. The loop's state is the program's state from the
  first moment.
- The reference and the relation between it and the pump hold as before, with
  the new event one more event; if a premise changes, say so in the
  reference's docstring.

Settle, and record under Decisions:

1. Whether the starting event is a source like any other (the host gives it;
   a program that does not hold it is not given it), or the one thing every
   program is given. The first is the fold; take the second only with a
   reason.
2. Order at the start: the host must know what the program holds in its first
   state before it can give the event.
3. What a monitor records for `init` now.

Judge by how `ask.py` reads. A program with nothing to do at the start should
say nothing about starting.

Commits that each pass the checks. The record last, with what the trace's
JSON became, for `spec/`.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

- [x] `Started`, offered by every host; the asker and `FirstDoubled` hold it
- [x] `init` gives only a state; `UNSTARTED` goes; the pump starts made
- [x] The relation, tested with a cause at the start; the record

## Decisions

1. **A source like any other.** `tea.Started` (`tea/host.py`) is given by the
   host, as a source gives any event, so only to a program that holds it. The
   pump does not queue it itself, because then no host could give a dense
   source's reading just before it. A probe (`trash/started_sampled_probe.py`)
   shows `Sampled(Time, at=Started)` agreeing with its reference only because
   the host gives the time first. So the reference's premise stands unchanged.
2. **Order.** A pump, once made, holds `init()` and has reconciled both
   level-outputs, so the host knows what the program holds before it gives
   `Started`. The pump's first-call branches (`last_applied is None`) go.
3. **The monitor** records `init` as `("init", (), first_state)`.
4. **The asker** holds `Each(tea.Started)` for good, and causes `Hello` there.
   It is given `Started` once, so holding it after the start costs nothing,
   and dropping it would need a state the asker does not otherwise have. The
   canvas says nothing about starting.
5. **`FirstDoubled`** now has three states: `"unstarted"`, `"started"`, or the
   first doubled. That is the only way it can still test that the pump
   reconciles before it performs: it must newly hold `Doubled` at the step
   that causes the doubling. A program that behaves differently before its
   start holds that difference itself.

## Open Questions

- Every host must give `Started` itself, one line each: a little
  program-independent code in every host. 024 (a generic host) could absorb it.
- `tea.Each(tea.Started)` reads as "each start" for an event given once. I
  kept `Each` rather than add a kind of subscription for it.

## Final report

Three commits, each passing the checks: pyright 0, ruff clean, 32 tests (31
kept, plus "a cause at the start"). Each changed test was seen red, as the
commit messages say. The library lost `Unstarted`, `UNSTARTED`, and its
`None`-to-start case in `step`, the pump and the tests.

**The wire.** An `init` record's result is the first state alone. It was
`[state, [caused...]]`: `{"function": "init", "arguments": [], "result": 0}`.
`Started` is an ordinary event, `{"Started": {}}`, and appears in an `update`
record only for a program that holds it. The asker's trace now begins with
`init`, then `update(0, Started)` giving `[0, [{"Hello": {}}]]`.

**Owed.** `spec/` (025): `init` gives a state; there is no `start(program)`
beside `step`; the asker's `Hello` is caused at `Started`
(`spec/ask/README.md`, "`init` is `(0, [Cmd("hello", None)])`"). In
`rationalize.md`: "For the owner" item 3 (`tea.UNSTARTED`) is moot, and
criterion 2 could add that a host gives `Started`.
