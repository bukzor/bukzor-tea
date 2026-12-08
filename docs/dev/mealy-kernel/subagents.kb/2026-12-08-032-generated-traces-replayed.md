---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - TeaTrace/Spec.lean # the programs, by name
  - TeaTrace/Main.lean # `lake exe tea-replay PROGRAM FILE...`
  - /trash/3cab9bb/python/traces.py # `traced`, each program's script, vocabulary and performer; read only, as all of `/trash/3cab9bb/`
  - /trash/3cab9bb/python/tea/host/testing.py # `Script`, `play`
  - /trash/3cab9bb/python/tea/core/par_test.py # `an_event`: how its test generates events, placed and not
---

# Generated traces, replayed, and their number said

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

Seven traces tie the Lean's programs to the Python's: 111 records or so, of
seven scripts someone chose. Generate many more from the Python and replay them
in Lean, so that what ties every theorem of `Tea/` to the Python is not seven
examples.

1. `TeaTrace/generate.py`, run from an export of the Python
   (`cd trash/3cab9bb/python && /…/python/.venv/bin/python <package>/TeaTrace/generate.py OUT N SEED`):
   for each program of `traces.py`'s `TRACES`, by the name `TeaTrace/Spec.lean`
   gives it, writes `N` traces to `OUT/<program>/<k>.jsonl`, each the records of
   the program run through a script drawn at random from a seeded generator,
   with that program's performer, exactly as `traced` makes a trace. A script's
   events are drawn from those the program can be given, with ones it does not
   hold among them: each class its subscriptions may name, placed and unplaced
   for a row (at each index, past the row's end, and two deep), several in one
   beat, and beats enough that a part changes what it holds (the canvas runs,
   pauses, opens its help). Say in a docstring what each program's events are
   drawn from. It imports the Python and changes nothing of it.
2. Replay them: `lake exe tea-replay PROGRAM OUT/PROGRAM/*.jsonl` for each
   program. A script, `TeaTrace/replay-generated.sh OUT`, runs the seven and
   fails if any fails.
3. Run it with `N = 200`, seed 0, into `/trash/032k/generated/`, and report, for
   each program: files, records, and how many agreed. Report also how varied
   they were: for each program, the number of distinct messages given, and of
   `Updated` records that caused at least one output.
4. **A divergence is the result this unit exists to find.** Do not mend the Lean
   and do not weaken the generator to avoid it. For each kind of divergence,
   report in Open Questions the smallest trace that shows it (cut the script
   down by hand or by a loop), the record, what the Lean gave, and which of the
   two you believe is wrong and why: the transcription in
   `TeaTrace/<Program>.lean`, the Lean's `Run`, `row` or `placing`, or the
   Python.
5. Check that the replay can fail here: one generated file with a record changed
   is refused.

Nothing is committed under `/trash/`. `lake test` is not changed: the generated
traces are not in the repository, and the count reported is of this run.

**Scope (only these files):** `TeaTrace/generate.py`,
`TeaTrace/replay-generated.sh`, `/trash/032k/`; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
