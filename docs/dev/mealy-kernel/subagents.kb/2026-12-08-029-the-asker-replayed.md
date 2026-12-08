---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - subagents.kb/2026-12-08-028-records-the-wire-and-replay.md # its Final report says how a trace is turned on
  - TeaTrace/Wire.lean
  - TeaTrace/Replay.lean
  - TeaTrace/HeldAgain.lean # the pattern to follow
  - TeaTrace/Spec.lean
  - Tea/Row.lean # `pair`, `row`, and a row's subscriptions
  - /trash/3cab9bb/python/traces.py # which program each trace is of, and its script; read only, as all of `/trash/3cab9bb/`
  - /trash/3cab9bb/python/ask.py
  - /trash/3cab9bb/spec/ask/
---

# The asker, and two side by side, replayed

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`lake test` replays the two traces of `held-again` and lists five as not yet
replayed. Turn on: `ask/traces/asked-twice.jsonl` (`ask.Asker()`) and
`ask/traces/two-side-by-side.jsonl` (`MachinePair(Asker(), Asker())`, in Lean
`Tea.pair`).

Write the program in Lean, in a new file `TeaTrace/Ask.lean`, from the Python at
`/trash/3cab9bb/python/` (the commit the traces settle at; `/python/` and
`/spec/` in the working tree are being changed, so do not read them): each type
and each of the machine's four functions beside the Python it transcribes, in a
docstring, and transcribed plainly, branch for branch, so a reader can hold the
two side by side. Then its wiring (how a message is read and how its causes,
subscriptions and views are written), and its entries in `TeaTrace/Spec.lean`:
the program in `programs`, and `some` of it at each of its traces.

- The reference moved while this unit ran, from `234ad32` to `3cab9bb`: the
  programs are the same, and the wire now writes a class (a source a
  subscription names) as `{"Tick": null}`, which is `Wire.aClass "Tick"`
  (`TeaTrace/Wire.lean`; `TeaTrace/HeldAgain.lean` uses it). Write each class
  so, and check against `/trash/3cab9bb/spec`.
- A performer is not part of the program: what one gave is in the trace, as a
  message.
- If `TeaTrace/Wire.lean` lacks a kind this program's records hold, add it there
  with a docstring naming the Python it writes as; two other units add to that
  file and to `TeaTrace/Spec.lean` now, each its own lines: add yours alone, and
  build again if the file changed under you.
- Do not change `Tea/` or `TeaTrace/Replay.lean`. If the replay cannot say
  something this program needs, stop and say what, in Open Questions.
- Check with `lake test -- /trash/3cab9bb/spec` (from this package's root, the
  path made absolute): each of this unit's traces says how many records agree. A
  divergence is a finding: first suspect the transcription; if the Lean's `Run`,
  `row` or `placing` gives what the Python does not, stop and report the record,
  both values, and why, in Open Questions.
- Show that the replay sees this program: on scratch (`/trash/029k/`), a copy of
  each trace with one record changed (a view, a cause, what is held) is refused,
  by `lake exe tea-replay`.

`lake build` passes, no `sorry`. Nothing is proved here.

**Scope (only these files):** `TeaTrace/Ask.lean`, your lines of
`TeaTrace/Spec.lean` and `TeaTrace/Wire.lean`, `/trash/029k/`; this file's
sections below.

## Steps

- [x] `TeaTrace/Wire.lean`: what a row's records hold (`Wire.inPlace`,
      `Placeable`, `Unplaced`; the coordinator committed it with `aClass`)
- [x] `TeaTrace/Ask.lean`: the asker, and the pair of two
- [x] `TeaTrace/Spec.lean`: `asker`, `askers`, their two traces
- [x] changed records refused (`/trash/029k/`)

## Decisions

- `Msg` is `Tea.BuiltinMsg Event`, as in `HeldAgain.lean`, so `update` has a
  fourth case (`_`) the Python's `match` lacks: a `Time` or a `Sample`, which
  `Each(Started | Ask | Doubled)` never gives. Its docstring says so.
- A row's events may be placed. `Placeable E` (`Wire.lean`) is `Placed(i, e)` to
  any depth, with `Places`, its wire and its reader. A part's subscription is
  `Unplaced U`, since `Subscription`'s `E` is an `outParam`: `Builtin` has
  `Event` for `E`, and a row's parts need `Placeable Event`. `Unplaced.part`
  lifts a program to a part. Unit 030 reads the same.
- `Wire.lean` imports `Tea.RowExamples` for the `Sig.two` instances
  (`Subscription`, `DecidableEq`); the file is built anyway.
- A row's causes, subscriptions and views are written by hand (`Asker.cause`,
  `Asker.subscription`, `Asker.view`, `wiringAskers`): the `Σ` instance of
  `Wire` writes `Placed`, which is wrong for a subscription (`InPlace`), and
  `(Sig.two sig sig i).C` does not reduce for a variable `i`, so there is no
  instance to find.

## Open Questions

None. Both traces agree on every record at the first run.

## Final report

- `lake build TeaTrace tea-replay` and `lake test -- <repo>/trash/3cab9bb/spec`
  pass, Lean 4.36.0, 2026-12-08, no `sorry` or `axiom` in `TeaTrace/Ask.lean`.
  Nothing is proved here.
- `ask/traces/asked-twice.jsonl`: 13 records agree with `asker`.
  `ask/traces/two-side-by-side.jsonl`: 17 records agree with `askers`
  (`Tea.pair` of two). The Python read is `/trash/3cab9bb/python/ask.py`
  (identical to `234ad32`'s).
- Refused by `lake exe tea-replay` (`/trash/029k/`, `make.py` makes the copies,
  a changed record each): a view, a cause, what is held, and a message's
  `doubled`, in `asked-twice`; a view, a cause and what is held, in
  `two-side-by-side`. Each names the line and what the machine gave.
- Results: `TeaTrace/Ask.lean`, `TeaTrace/Spec.lean` (`asker`, `askers`),
  `TeaTrace/Wire.lean` (committed by the coordinator), `claims.md` (TEA_REPLAY,
  TEA_PROGRAM's "Not built").
