---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `/trash/024k/` (`cases.py`, `outputs.py`, `transcribe.py`; output
      `outputs.txt`, Lean text `expected.lean.txt`): thirteen cases over six
      rows, from the Python at `/trash/aabeb8b/python/`.
- [x] `Tea/RowExamples.lean`: `PEv`, its `Places` and `Subscription` instances,
      the six rows by `row` and `pair`, and per case an example for `begin` and
      one for `rowRuns`, each by `decide`.
- [x] A wrong expected value is refused (`/trash/024k/Check.lean`).
- [x] `import Tea.RowExamples` in `Tea.lean`; `lake build` passes.

## Decisions

- Rows: `doublerPoked`, `pokedDoubler`, `twiceTwice`, `witnessDoublerPoked` (a
  `MachineParallel` of three), `witnessThenDoublerPoked` (the brief's
  `MachinePair(a, MachinePair(b, c))`), `witnessDoublerThenPoked`; the rows of
  `par_test.py` whose parts the Lean has. The two with a `Counter` are left out.
- A part's causes are `Double` and its subscriptions `PSub` (`Subscr` over
  events that may be placed), one type for every part, so `decide` can compare
  an output as paths and values (`whole`, `see2`, `see3`, `seeRight`,
  `seeLeft`). `quiet` gives `Witness`, `Twice` and `TimesPokesOnceTicked` the
  `Double` cause type; they cause nothing.
- A place in an output is the list of indexes it passes through: `[1, 0]` for
  `Placed(1, Placed(0, _))`. A row's view, a function of the index, is the tuple
  of its parts' views at each index (the leaves, in order, for a nested row).
- Two local instances per `Fin 2` (`DecidableEq` of a place's `U` and `M`) and
  one `Subscription`, by `match`, say what `Sig.two` leaves stuck at a variable
  index; `Sig.pair` and `pairP` name a pair as a part of a larger row.
- `set_option synthInstance.maxSize 1024` in the file: `decide` needs
  `DecidableEq` of the output's nest of lists, pairs and options.
- The expected text was appended to the file by `cat` from `expected.lean.txt`,
  as the script printed it, not retyped.

## Open Questions

- None: no case differs between the Lean and the Python.

## Final report

- Result: for thirteen cases, `begin` and every event's outputs of `Run` of a
  row (caused, subscriptions, views, each with its place) equal the Python's at
  `/trash/aabeb8b/python/`. Events: in no place; at each index; past the row's
  end; nested two deep; the same event to parts that hold the same subscription
  (`twiceTwice`); parts that change what they hold. `lake build` passes on Lean
  4.36.0 (2026-12-08); no `sorry`; `#print axioms` of each of the 26 examples,
  made theorems in `/trash/024k/Axioms.lean`: `[propext]`.
- Wrong values refused: `/trash/024k/Check.lean` (four wrong expectations, each
  refused by `decide`); a `Places.un` that gives an event at another index
  breaks 8 examples, and a changed part (`doublerP [2]`) breaks 3
  (`/trash/024k/Mutant.lean`, `Mutant2.lean`).
- Script:
  `cd trash/aabeb8b/python && /…/python/.venv/bin/python ../../024k/outputs.py`
  (and `transcribe.py`, the same way); output `trash/024k/outputs.txt`.
- Touched beyond the brief's file list: `claims.md` (TEA_PROGRAM names this
  check), as the unit rules allow. Not touched: `docs/tea.md`, "Checked against
  the Python", which could now name rows.
