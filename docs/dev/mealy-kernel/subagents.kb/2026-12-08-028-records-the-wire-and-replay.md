---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - docs/decisions.md # D-012 (libraries), D-020
  - Tea/Machine.lean
  - Tea/Subscription.lean
  - Tea/Run.lean # another unit is changing its `step` now; its signature stays
  - Tea/Running.lean
  - Tea/SubscriptionLaws.lean # `Builtin`: subscriptions built of `Each` and `Sampled`
  - /trash/7876410/python/tea/record/monitor.py # the records; read only, as all of `/trash/7876410/`
  - /trash/7876410/python/tea/record/trace.py # `replay`, `from_json`
  - /trash/7876410/python/tea/record/wire.py # `encode`, `same`
  - /trash/7876410/python/traces.py # which program each trace is of
  - /trash/7876410/python/tea/core/fixtures.py # `HeldAgain`, `HeldAgainWithinAnEvent`, their events
  - /trash/7876410/spec/held-again/traces/
---

# Records, the wire and replay; the first program replayed

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

The port is done when `lake test` replays every trace under `/spec/*/traces/`. A
trace is the records of a monitor of a program's run as a tea machine
(`Running(program)`, in Lean `Tea.running P`): `Began`, then `Held`, `Showed`
and `Updated` records, one JSON object a line. Build the replay, and replay the
two traces of `spec/held-again/`. Three later units add the other programs, each
from this one's pattern, so what a program's author must write is the thing to
keep small and plain.

Read the traces from `/spec/` of the repository's working tree at test time, but
write the programs from `/trash/7876410/python/`, the commit the traces settle
at.

1. A new library `TeaTrace` (`lakefile.toml`; files under `TeaTrace/`), which
   may import `Lean.Data.Json` (the core libraries `Mealy` and `Tea` may not).
   Add it to `defaultTargets`.
2. `TeaTrace/Wire.lean`: what `wire.py`'s `encode` writes, for the kinds a trace
   holds: an `Output`, a list, a `Placed` (`⟨i, x⟩`; see how a trace writes
   one), `Each`, `Sampled`, a `Sample`, `Time`, `Started`. A value is compared
   as the Python's `same` compares it: by what it is written as.
3. `TeaTrace/Replay.lean`: the records, read from a line of JSON; and `replay`,
   as `trace.py`'s: the machine is begun at each `Began` and given each
   `Updated`'s message at the state it has reached, and each record is checked
   against what the machine gave: a divergence is the record and what the
   machine gave instead, as JSON. The machine replayed is any `Tea.Machine` with
   a way to read its message from JSON and to write its causes, subscriptions
   and view (a structure or class of those four functions, with docstrings). A
   message that cannot be read is a failure that names the line, not a
   divergence skipped.
4. `TeaTrace/HeldAgain.lean`: the events of `fixtures.py` that these traces
   hold, `HeldAgain` and `HeldAgainWithinAnEvent` as `Tea.Machine`s, each beside
   the Python it transcribes, their subscriptions built of `Each` and `Sampled`
   (`Builtin`, or a type of the file's own if that reads better), and `running`
   of each as the machine replayed.
5. `TeaTrace/Spec.lean`: the table of traces, as `traces.py`'s `TRACES`: each
   path under `/spec/` and the machine that replays it. A function in `IO` that
   lists every file under `spec/*/traces/`, replays each by the table, and
   fails, saying which, on a divergence, on a line it cannot read, **and on a
   file the table does not name**. For now the five traces of the other programs
   are named in the table as not yet replayed, and listed by the function as
   such without failing; say in the Final report how a later unit turns one on.
6. `lake test` runs it: `MealyTest.lean` (or a second file of the test library)
   calls it at elaboration, so a divergence fails the build as a law that
   disagrees does. Also an executable, `lake exe tea-replay PROGRAM FILE...`,
   that replays the files given against the program named, and prints how many
   records of how many files agreed: a later unit replays generated traces by
   it.
7. Show that the replay sees: on scratch (`/trash/028k/`), a copy of each trace
   with one record changed is refused, and `held-again-within-an-event` is
   refused against the old rule 5 if `Tea/Run.lean` still has it when you run
   (the other unit may have landed; say which you saw).

`lake build` and `lake test` pass, no `sorry`. Nothing here is proved: say so,
and that TRACE_IS_RUN is not stated.

**Scope (only these files):** `TeaTrace/`, `lakefile.toml`, `MealyTest.lean` or
a new test file beside it, `/trash/028k/`; this file's sections below. `Tea/` is
not yours: if the replay needs something of it (a `DecidableEq`, a `Places`
instance), define it in `TeaTrace/` and say so in Decisions.

## Steps

- [x] `TeaTrace/Wire.lean`, `TeaTrace/Replay.lean`, the library in
      `lakefile.toml`
- [x] `TeaTrace/HeldAgain.lean`
- [x] `TeaTrace/Spec.lean`, `MealyTest.lean`, `lake exe tea-replay`
- [x] the replay refuses a changed record and the old rule 5 (`/trash/028k/`)

## Decisions

- `Time` and `Started` are structures in `TeaTrace/Wire.lean`, since every host
  gives them; a program's event type holds them as constructors.
- `Placed` is written for `Σ i : Fin n, M i`, the pair `Tea/Row.lean` uses, and
  by `Wire.placed` for an event a program's type places.
- `same` compares `Json.compress`. Lean's objects keep keys sorted, so the order
  of fields is not compared, as Python's `json.dumps` would; a class's fields
  have one order, so no trace differs by it.
- Reading an instance ignores fields beyond those read; the Python's constructor
  refuses them.
- A `Program` is a name and its replay closed over the machine and its `Wiring`,
  so one table holds programs of any types. A table entry with no file fails
  too. The monitor's name is not checked against the program's, as in the
  Python.
- `specDir` is `../../../spec`: `#eval` runs in the package root (checked by
  `IO.currentDir`). Nothing of `Tea/` was needed.

## Open Questions

- Lake does not track the traces: `lake test` replays them only when `MealyTest`
  or a module it imports is rebuilt, so a trace changed or added alone goes
  unchecked until then. A library's `needs` is awaited but not traced (Lake
  4.36.0, `Module.recFetchPreSetup`). An executable `testDriver` would run each
  time; that is the coordinator's to choose.

## Final report

- `lake build` (with `TeaTrace`), `lake build tea-replay` and `lake test` pass,
  Lean 4.36.0, 2026-12-08; no `sorry` or `axiom` in `TeaTrace/` or
  `MealyTest.lean`. Nothing here is proved; TRACE_IS_RUN is not stated.
- `lake test` and `lake exe tea-replay`: 17 of 17 records agree in each
  `held-again` trace; the five others are listed as not yet replayed.
- Refused (`/trash/028k/`, `make.py` makes the copies): one record changed in
  each trace (`refused.lean`: line 17 and line 3 diverge), a file the table does
  not name, a table entry with no file; by the exe, a message that cannot be
  read and a line that is no JSON, each naming the line.
- Unit 027 landed while this ran (`f3815ea`), so `Tea/Run.lean` held the new
  rule 5. The old rule, copied into `old-rule.lean`, is refused by
  `held-again-within-an-event` at lines 13 and 17 (`old-rule.out`) and agrees
  with `a-tick-then-held-again`.
- A later unit turns a trace on: write `TeaTrace/<Program>.lean` after
  `HeldAgain.lean` (events with `Wire` and a reader, the machine, `wiring`),
  then in `TeaTrace/Spec.lean` a `Program.of NAME (Tea.running P) wiring`, add
  it to `programs`, and replace `none` by it in `traces`.
- Results: `TeaTrace/`, `lakefile.toml`, `MealyTest.lean`, `claims.md`
  (TEA_REPLAY, and TEA_PROGRAM's "Not built").
