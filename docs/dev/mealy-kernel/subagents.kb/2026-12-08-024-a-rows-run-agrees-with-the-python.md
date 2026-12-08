---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - subagents.kb/2026-12-08-016-run-outputs-agree.md # the same check, of one program; follow its method
  - Tea/RunExamples.lean
  - Tea/Row.lean
  - /trash/023k/Break.lean # rows of the example programs, and a `Places` instance; scratch, read only
  - /trash/aabeb8b/python/tea/par_test.py # `row_run`, `an_event`, the rows it runs; read only
  - /trash/aabeb8b/python/tea/par.py
---

# A row's run agrees with the Python's

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/RunExamples.lean` holds eight programs of `/python/tea/run_test.py` and
checks each one's run, whole, against the Python's. Do the same for rows, in a
new file `Tea/RowExamples.lean`, against the Python **as exported at
`/trash/aabeb8b/python/`** (not `/python/`, whose working tree is mid-change).

1. A script `/trash/024k/outputs.py`, run as
   `cd trash/aabeb8b/python && /…/python/.venv/bin/python ../../024k/outputs.py`
   (the repo's `/python/.venv`), prints for each case the first output and each
   event's outputs of `run.Run` of the row: causes, subscriptions, views. Rows:
   `MachinePair` of two of the fixtures; `MachineParallel` of three; and
   `MachinePair(a, MachinePair(b, c))`, places nested. Take the rows of
   `par_test.py`'s `it_is_its_parts_runs_side_by_side` where the Lean has their
   programs. Events, at least eight lists in all: in no place; at each index;
   past the row's end; nested two deep for the nested row; a list where two
   parts are given the same event; one where a part changes what it holds.
2. In `Tea/RowExamples.lean`: the event type with places (a constructor for
   `Placed(i, e)`, and its `Places` instance, each with a docstring saying what
   of the Python it is), the same rows by `row` and `pair`, and one
   `example ... := by decide` for each case, its expected value transcribed from
   the script's output and not from the Lean. If `decide` cannot compare an
   output (a view is a function of the index), compare it at each index, as
   016's `whole` compares a triple.
3. Check that a wrong expected value is refused, on scratch.
4. Add `import Tea.RowExamples` to `Tea.lean`. `lake build` passes, no `sorry`.

If the Lean and the Python differ on any case, stop: the smallest case goes in
Open Questions, with both values, and its example stays out of the build.

**Scope (only these files):** `Tea/RowExamples.lean`, `Tea.lean`,
`/trash/024k/`; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
