---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's two sentences; "From the reconciled account"
  - python/docs/dev/claims.kb/design.md # read principles/ and architecture/a-monitor-is-placed-explicitly.md, every-binding-replays-the-traces.md
  - docs/dev/formalization.md # RUNS, WORLD, RECORD, and OWNER's WITNESS; read only
  - python/tea/ # monitor.py, trace.py, wire.py, run.py, changes.py, pump.py, host.py, testing.py
  - python/traces.py
  - spec/README.md # the sections on traces and on a host
  - spec/ # the traces
---

# A run witnessed by its trace: probed

**Parent:** [the plan](../rationalize.md) (sixty-second)

## Problem Statement

The owner wants "a spec that implementations can easily be checked against"
(the ledger's `SPECCED`). The reconciled account finds it met for a program
and not for what runs it (`/docs/dev/formalization.md`, WITNESS): a trace
records a program's calls, and replaying it against another binding's
program checks that program. Nothing checks another binding's run
(`Run`, `Changes`), pump or host: those are witnessed only by writing the
same trace from the same script, in Python. The account's own remedy: "A
record of each event taken would meet it." U_MOMENTS is the same gap seen
from a script: which events are given together is in no trace.

The TypeScript binding is to be ported against these traces next, so what
a trace must hold is settled first. This is a probe: nothing in the real
tree changes but this file. Build, as full copies of `python/` and `spec/`
at `HEAD` under `trash/062/`, each passing its checks:

- `W/`: the plainest form in which a trace witnesses a run. The library
  already monitors any machine under a name, and `Run` is a mealy machine
  over events: start from monitoring it, and add a kind of record only if
  that cannot do it (`design/principles/kinds-are-counted-and-folded.md`).
  A monitor never writes state.
- a second tree only if a contending form earns it.

Answer by what you built:

1. What does a trace of a run hold, per event taken: the event, what the
   program was given, what was caused, shown and held? Is one event's
   batch (U_MOMENTS) visible? Show the lines for
   `spec/ask/traces/` and `spec/counter-and-book/traces/`.
2. Replay: given such a trace and another `Run` (write a deliberately
   wrong one: wrong order of messages, a subscription's machine not reset,
   a dropped `Hold`), does replay name the first record it does not
   reproduce? A test for each fault.
3. The host and the pump: what of them does the trace witness (the order
   of performing `Hold` and `Show` before what a call caused; reading each
   dense source before every event; failing for good), and what stays
   unwitnessed? Say what a second kind of record, or a script format, would
   add and cost.
4. Does a program-level trace then say anything the run-level one does
   not? If one subsumes the other, say which the spec should keep
   (`design/goals/nothing-is-kept-without-a-use.md`).
5. Lines in `tea/`, the scorer (`measure/`, read only), trace lines
   changed by file, and the spec sentences that change, old beside new.

Report, at most 70 lines, ending with the form you would take, the
strongest case against it, and what a TypeScript port would implement to be
checked by it. Commit this file only; do not push.

**Scope (only these files):** this file; `trash/062/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
