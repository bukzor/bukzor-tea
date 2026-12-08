---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "From the reconciled account"; "Vetoable, not waiting", item 24
  - python/.claude/rationalize.kb/2026-12-08-062-a-run-witnessed-by-its-trace.md # its record; its tree is trash/062/W, built on 14428e1
  - python/.claude/rationalize.kb/2026-12-08-066-the-row-landed.md # its Final report: what HEAD is now
  - python/docs/dev/claims.kb/design/architecture/every-binding-replays-the-traces.md
  - python/docs/dev/claims.kb/design/architecture/a-monitor-is-placed-explicitly.md
  - python/README.md
  - spec/README.md
---

# A run witnessed by its trace: landed

**Parent:** [the plan](../rationalize.md) (sixty-seventh)

## Problem Statement

Unit 062 probed it: `Running(program)` is the run as a tea machine, so
`Monitor` and `replay` take it unchanged, and a trace of it records each
event a run is given with each call's output. Land that form (its `W/`) in
the real tree. `W/` was built on `14428e1`; since then unit 066 made places
indexes and renamed `Par`, so this is a port by hand onto `HEAD`, not a
copy. Commit in steps a reviewer reads apart: the library; the traces
regenerated and the spec; the docs.

Decided, do not reopen:

- The traces under `spec/` are of a monitor of the run, and those of a
  program's monitor go: one kind of trace in the spec. Monitoring a part
  stays a library feature, tested in `tea/`.
- No script format, and no record of `Changes`: a host and a pump are not
  checked by replay. The spec says so in one sentence, as what a binding's
  host is not yet checked against.

Two things 062 left that this unit settles by building:

1. "Events in no place are read in the top vocabulary, so parts' event
   classes of one bare name cannot share a run trace." After 066 a
   vocabulary names its parts' vocabularies by index. Find out whether an
   event in no place can be read by trying each part's vocabulary that
   holds its name, refusing only a real ambiguity, with a message; or state
   the limit in the spec and test the refusal. Take the plainer.
2. 062 found that no trace under `spec/` catches a subscription's machine
   that is not reset when its subscription is dropped and taken up again.
   Add one script to an existing example's traces that does (the canvas,
   or the fixture's `Poke` promoted), so that a binding's run is checked
   on it.

Then make true again what names the old form: `python/README.md`, the
plan's acceptance criterion 5, the two ledger claims above (drop nothing
from `every-binding-replays-the-traces.md` but say what a binding now
implements to be checked: the run, the wire and replay, no pump or host),
and an item on
`python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
for what the TypeScript port, the Lean and the ledger now owe.

Report the scorer before and after, the trace lines by file, and each spec
sentence changed, old beside new.

**Scope (only these files):** this file; `python/**` except
`.claude/rationalize.md`'s sections other than "Acceptance criteria";
`spec/**`.

## Steps

Read at `aabeb8b`. W's `run`, `pump`, `host`, `loop` taken whole (unchanged
since `14428e1`), the rest ported by hand. Checks pass: 120, 122, 125 tests.

- [x] The wire: a name in no place read in its parts' vocabularies
- [x] `Running`, the host and pump handed it; the traces regenerated
- [x] `HeldAgain`'s trace, and `run_trace_test.py` (each fault seen red)
- [x] The spec; the README, criterion 5, the two claims, the todo item

## Decisions

- Item 1, built: a name the top vocabulary lacks is read as the one class
  its places' vocabularies read it as, at any depth (`wire.known_as`); two
  classes are refused, naming both modules. Plainer than the limit: the
  limit made a caller merge parts' event classes into the top by hand
  (062's `EVENTS`), where a dict merge refuses nothing.
- Item 2: the canvas cannot catch it. Its one stateful subscription samples
  the time, read before every event, so a stale latest is replaced before
  any frame (checked: the not-reset run replays both canvas traces clean).
  So the fixture `HeldAgain` (`tea/fixtures.py`) gets `spec/held-again/`.
- `Running.init` and the pump each call `subscriptions`, so a program's
  monitor records `Held` twice at the start: library and traces are one
  commit, and the row law in `ask_test.py` monitors programs (48 -> 49).
- Kept 062's form: `begin(program)` for tests, the pump building its first
  output inline. A `begin` of the run machine loses the message type the
  row tests read (`Output[object, ...]`).

## Open Questions

- The run machine's type is written three times (host, pump, testing); an
  alias would read better. Not added unasked.

## Final report

Scorer (`measure/`, its TypeScript, built in `trash/067/measure`):
432 -> 474 (+42): `Running` 21, `Pump.__init__` 29 -> 35 (heaviest),
`wire.kinds`/`known_as` 10, `decode` -1, `refuse_unless_values` 3,
`Host.__init__` +2, `Pump.take` +1.

Trace lines: asked-twice 18 -> 13, two-side-by-side 33 -> 17,
run-pause-step 24 -> 21, key-and-frame-together 18 -> 19,
clicked-up-up-down 18 -> 13; new `held-again/traces/a-tick-then-held-again`
17. The wire: an `Updated`'s message is an event, its `caused` `Output`s.

Spec, old -> new:
- host: "a pump and modules, and knows no program" -> "a pump of a run and
  modules ... handed the run as a tea machine ... whoever makes the host
  places the monitor".
- pump: "holds a run" -> "holds a run as a tea machine"; `Running` defined.
- traces: "the records of a program's monitor" -> "of a monitor of a
  program's run"; "`Updated`, then `Held` and `Showed` at the next state" ->
  "one `Updated` per event: the event and each call's `Output`"; new: what a
  binding implements (run, wire, replay), and "A binding's host and pump are
  not yet checked against anything: no trace records what a pump performs,
  or in what order."
- wire: "What is in no place ... is not told apart" -> read in the one
  part's vocabulary that holds it, two refused.
- failure: a run's trace "ends at the last event the run kept".

Deviation: four commits, not three (the wire first; library and traces
together). Side effect: `measure/` lost its Python project mid-unit, and one
`uv run` there rebuilt `/home/bukzor/repo/github.com/bukzor.sandbox/.venv`.
