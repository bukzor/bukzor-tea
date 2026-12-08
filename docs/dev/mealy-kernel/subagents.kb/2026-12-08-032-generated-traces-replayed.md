---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `TeaTrace/generate.py`
- [x] `TeaTrace/replay-generated.sh`
- [x] the run: `N = 200`, seed 0, into `/trash/032k/generated/`
- [x] each divergence cut down to its smallest trace: there was none
- [x] a changed record is refused
- [x] commit

## Decisions

- Events are drawn unplaced for the asker, the canvas and the two held-again
  programs. No host gives them a placed event, since none causes anything a
  performer answers in a place, and their Lean readers read none.
- No `Time` is drawn. A reading is the host's own, given before every event at
  the world's clock, which each beat moves on by 0, 1 or 16 ms or up to 5 s.
- `Started()` is drawn one event in ten, for every program: a class the
  held-again programs and the canvas do not hold. No `Tock`, which none names.
- The script replays the programs that have a directory under OUT: six, not
  seven. Spec.lean has six programs, and the canvas has two of the seven traces.
- `generate.py` puts the working directory on `sys.path`, so the brief's command
  runs as written. Each program has its own generator, seeded by `SEED` and its
  name. OUT's directories must not already exist.

## Open Questions

None. No trace diverged, so there is nothing to cut down.

## Final report

Run on 2026-12-08, with Lean 4.36.0 and the Python at `3cab9bb`
(`/trash/3cab9bb/`). Output is in `/trash/032k/generate.out` and
`/trash/032k/replay.out`.

- Per program, 200 files each: records, all of which agree; distinct messages
  given (those not a `Time`); `Updated` records that caused an output.
  - held-again: 9090; 918 (22); 1519
  - held-again-within-an-event: 9924; 980 (22); 1912
  - counter-and-book: 10694; 1050 (130); 3465
  - asker: 13350; 1095 (163); 6375
  - askers: 13674; 1923 (1012); 5274
  - canvas: 9490; 997 (7); 2796
  - In all, 66222 of 66222 records agree, in 1200 of 1200 files.
- States reached, by the number of files (of 200) that reach each. The counts
  come from `/trash/032k/reached.py`, which matches a marker string.
  - canvas: runs, 183; opens its help, 150; given an unbound key, 152.
  - askers: an event past the row's end, 182; one two deep, 133.
  - counter-and-book: the book fails, 173; the book shows another text, 107; the
    count goes below zero, 120; an event past the row's end, 181.
  - held-again: the sample dropped, 190; a sample given, 119.
  - held-again-within-an-event: the sample at a poke dropped, 191; given, 147.
- The run reproduces: a second generation into another directory was identical
  (`diff -r`).
- The replay can fail. In `/trash/032k/changed/`, one cause in `askers/7.jsonl`
  and one view in `canvas/0.jsonl` were changed. `replay-generated.sh` named
  both lines, printed what the machine gave, and exited 1
  (`/trash/032k/changed.out`).
- Deviation: six programs, not seven (Decisions). `claims.md` TEA_REPLAY now
  names the two files and this run's count. `lake build tea-replay` passes, and
  no Lean file changed.
