---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `trash/062/W/` from `14428e1` (HEAD when begun; 066 has since moved
      HEAD): the run monitored as a machine. Checks pass, 107 tests.
- [x] Three faulty runs, each named at its first record (`W/python/run_trace_test.py`),
      each seen red with its fault switched off.
- [x] No second tree: no contender earned one (Decisions).

## Decisions

- `Running(program)` (`tea/run.py`): the run as a tea machine, State `Run`,
  message an event, cause an `Output`; it holds and shows what the program
  does. So `Monitor` and `replay` take it unchanged: no record kind, no
  replay code. Host and pump are handed it, so the monitor is placed by
  whoever makes the host: `Host(Monitor("asker", Running(asker)), ...)`.
- `Output` declared covariant in its message (as `Placed` is), so the pump
  takes the first output built of `Running`'s `object`-typed subscriptions.
- Not built: E, the run with `Changes` as one machine (what the pump
  performs, per call). It alone witnesses Hold/Show before causes and a
  dropped `Hold` by `Changes`; cost, a tagged output kind and a pump rewrite.

## Open Questions

- U_MOMENTS needs a script format; scripts and performers are Python-only.

## Final report

1. Per event taken, readings included: the event and each call's `Output`
   (caused, subscriptions, view); `Began Held Showed` first are `begin`'s
   output. Not the messages. A batch shows only by its consequences:
   `asked-twice` is `Time Started Time Ask5 Time Ask7 Time Doubled5 Time
   Doubled7`; the counter-and-book's `Started -> [Second(Get)]`, `Second(Got)`,
   `Increment` x2, `Decrement`, a `Time` before each. In `W/spec/`.
2. Yes, `Divergence.record` is the event's `Updated`: reversed messages at
   `Started` (two-side-by-side); a stale `Hold` at `KeyDown(r)` (canvas);
   a machine not reset at `Poke`, on a fixture only: no spec trace has it.
3. Witnessed, on writing: readings before every event, the queue's order
   (results behind a batch). Unwitnessed: `Changes`, Hold/Show before causes,
   failing for good. Replay checks a `Run`; a host is checked only by
   rewriting the trace from the script, which needs a script format (one
   line per moment; cost: a file kind, performers ported per binding).
4. The program trace adds the messages, and serves parts (the clock). The
   run trace checks a whole program's every call, so the spec keeps it alone;
   monitors of parts stay a library feature.
5. `tea/`: +119 -32 (run, pump, host, loop, testing), tests +33 -18; scorer 355 -> 379 (+24, `Running` 14,
   pump/host 6). Traces 111 -> 83 lines, bytes about even. Spec: "each the
   records of a program's monitor" -> "of a monitor of its run"; "`Updated`,
   then `Held` and `Showed` at the next state" -> "per event, one `Updated`:
   the event and each call's output"; host: "a pump and modules" -> handed a
   run; new: events in no place read in the top vocabulary, so parts' event
   classes of one bare name cannot share a run trace.

I would take W. Against it: replay checks only `Run`; `Changes`, pump and
host stay witnessed by Python rewriting. A TypeScript port implements `Run`
(each/Sampled/InPlace machines, given-by gate, start), `Output`, the wire
and `replay` over these traces; no pump or host.
