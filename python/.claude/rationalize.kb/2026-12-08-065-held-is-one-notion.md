---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "From the reconciled account"; "Vetoable, not waiting", item 6
  - docs/dev/formalization.md # RUNS; NOT_SIMPLE's GATE; UNDETERMINED's U_REHELD; LAWS' ERASE; read only
  - python/docs/dev/claims.kb/design/principles/a-rule-is-removed-by-a-change-of-presentation.md
  - python/docs/dev/claims.kb/design/architecture/a-subscription-is-a-mealy-machine.md
  - python/tea/core/run.py
  - python/tea/core/run_test.py
  - spec/README.md # what is held, and when a subscription's machine starts again
  - spec/held-again/
---

# "Held" is one notion

**Parent:** [the plan](../rationalize.md) (sixty-fifth)

## Problem Statement

The reconciled account (`/docs/dev/formalization.md`, GATE) finds that the
run judges what is held twice: at each message, and again as the event
ends. So a subscription dropped and taken up again within one event keeps
its machine, while across two events it starts again (U_REHELD), and two
conforming bindings could differ. Its simpler statement, which this unit
takes: a subscription's machine is kept only while the subscription is
held at every call of the event. "Held" is then one notion, and one dropped
and taken up within an event starts again. The account prices it at two
lines of `run.py`.

Do not take the other form the account names (held judged once, as the
event is taken): it breaks the spec's rule that a program is not given a
message from what it just dropped.

Land it:

- `tea/core/run.py`, and a test in `run_test.py` for each side: dropped
  and taken up within one event starts again; held through every call
  keeps its machine. See each fail before the change or by mutation.
- A test for ERASE, which has none: `Monitor(name, P)` gives what `P`
  gives, monitored or not, of a sink that returns. Beside the monitor.
- The spec's sentences on what is held, old beside new in your report;
  the traces regenerated (`uv run python traces.py`), with the lines
  changed by file. If `spec/held-again/` does not exercise the case within
  one event, add a script to it that does.
- `python/README.md` and the plan's acceptance criteria where they state
  the old rule; an item on
  `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
  saying that `Run.step` changed, how, and that U_REHELD is closed.

If it costs much more than the account's two lines, or changes any trace
but `held-again`'s, stop and report why before landing.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` and `.claude/rationalize.md`'s sections other than
"Acceptance criteria"; `spec/**`.

## Steps

- [x] Tests first: both sides in `run_test.py`, ERASE in `monitor_test.py`;
  each seen red, by the old run or by mutation.
- [x] `run.py`: a machine kept only while held at every call.
- [x] Traces regenerated; a trace of the case within one event in
  `spec/held-again/`; `run_trace_test.py` follows.
- [x] The spec, `python/README.md`, the todo item. The plan's acceptance
  criteria state no rule of keeping machines (item 4 says only that a
  message is given while its giver is held), so they are unchanged.

## Decisions

- `HeldAgain` cannot drop and retake within one event: each event gives it
  one message. A new fixture, `HeldAgainWithinAnEvent`, holds each position
  and the tick at each position, and the tick at each poke except just after
  a position: at a position, the position drops the poke sample and the
  tick-at-position sample takes it up again. Its trace reuses `HELD_AGAIN`'s
  script and shows both sides: at `Position(1)` the always-held sample keeps
  its machine; at the first poke the retaken one, started again, gives
  nothing.
- The ERASE test compares `begin` and `run.step` outputs of `FirstDoubled`
  (it causes, and changes what it holds) bare, under an unmonitored name, and
  monitored. So `begin` joins the core's facade, and the record's `core.py`
  names `Output`, `Started`, `begin`, `Doubled`, `FirstDoubled`.
- `run_trace_test.py`'s misrun copies the run, so it follows the rule; its
  "machine not reset" test now runs over both held-again traces.

## Open Questions

None.

## Final report

Checks: basedpyright 0, ruff clean, 139 passed. `run.py`: +2 lines
(`held_throughout`, its update), the `next_machine` line folded into the
comprehension, rule 5's comment reworded: within the account's price.

Red seen: "started again" against the old run; "kept" by a mutant that
restarts machines at an event of two calls; each ERASE assertion by a
monitor mutant (causes dropped; view lost only while monitored). The old
run fails the new trace (on disk and replay, at the first poke).

Traces: none of the five existing changed (regenerated, no diff). New:
`spec/held-again/traces/held-again-within-an-event.jsonl`, 17 lines. Wire
unchanged.

Spec, old beside new:
- Rule 5, old: "each subscription the program no longer holds is dropped
  with its machine, and each it newly holds starts its machine at its first
  state." New: "the machine of each subscription the program held before
  the event and after each of its calls is kept; each other the program
  holds starts its machine at its first state. So one dropped and taken up
  again starts again, within one event as across two."
- Intro and the binding paragraph name both fixtures' traces; the monitor
  law's "no test states it" now names the ERASE test.
