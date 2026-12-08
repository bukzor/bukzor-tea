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
  - /trash/3cab9bb/python/counter.py
  - /trash/3cab9bb/python/book.py
  - /trash/3cab9bb/python/web.py
  - /trash/3cab9bb/spec/counter-and-book/
---

# The counter beside the book, replayed

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`lake test` replays the two traces of `held-again` and lists five as not yet
replayed. Turn on: `counter-and-book/traces/clicked-up-up-down.jsonl`
(`MachinePair(counter.Counter(), book.Book())`, in Lean `Tea.pair`).

Write the program in Lean, in a new file `TeaTrace/CounterAndBook.lean`, from
the Python at `/trash/3cab9bb/python/` (the commit the traces settle at;
`/python/` and `/spec/` in the working tree are being changed, so do not read
them): each type and each of the machine's four functions beside the Python it
transcribes, in a docstring, and transcribed plainly, branch for branch, so a
reader can hold the two side by side. Then its wiring (how a message is read and
how its causes, subscriptions and views are written), and its entries in
`TeaTrace/Spec.lean`: the program in `programs`, and `some` of it at each of its
traces.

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
- Show that the replay sees this program: on scratch (`/trash/030k/`), a copy of
  each trace with one record changed (a view, a cause, what is held) is refused,
  by `lake exe tea-replay`.

`lake build` passes, no `sorry`. Nothing is proved here.

**Scope (only these files):** `TeaTrace/CounterAndBook.lean`, your lines of
`TeaTrace/Spec.lean` and `TeaTrace/Wire.lean`, `/trash/030k/`; this file's
sections below.

## Steps

- [x] `TeaTrace/CounterAndBook.lean`: events, classes, `counter`, `book`,
      `counterAndBook`, the wire of the row's causes, subscriptions and views,
      `running`, `wiring`
- [x] `TeaTrace/Spec.lean`: `counterAndBook` in `programs` and at its trace
- [x] `lake test -- /trash/3cab9bb/spec`; the replay refuses changed copies
      (`/trash/030k/`)

## Decisions

- The events are `Placeable Event` (`TeaTrace/Wire.lean`): `Got` arrives as
  `Placed(1, Got)`, `Increment`, `Decrement`, `Time` and `Started` in no place.
  A part's subscriptions are `Unplaced (Builtin Class.holds)` (`Unplaced.part`),
  so a part's `Each` does nothing at an event in a place, as `isinstance`.
- Both machines' messages are `BuiltinMsg Event`, as in `HeldAgain.lean`, so
  each `update` has a final branch the Python lacks: a message of an event the
  machine does not hold, which no run gives. It leaves the state as it is and
  causes nothing; each docstring says so.
- `Button.clicked` is an `Event`, the Python's `Message` being
  `Increment | Decrement`; the view `(Button, int, Button)` is the structure
  `Buttons`.
- The row's cause, subscription and view types are `Sig.two` applied to an
  index, which instance search cannot see through, so `CounterAndBook.lean`
  writes `Wire` instances for the three row types at `Row` (a subscription as
  `InPlace`, a cause and a view as `Placed`). Nothing was added to `Wire.lean`.

## Open Questions

- None. No divergence: the Lean's `Run`, `row` and `placing` give each record.
- `claims.md`, TEA_REPLAY: "the five traces of the other programs as not yet
  replayed" and "Not built" in TEA_PROGRAM are for the coordinator to reconcile
  once units 029 to 031 have landed.

## Final report

- `lake build` passes, Lean 4.36.0, 2026-12-08; no `sorry`, no `axiom` in
  `TeaTrace/CounterAndBook.lean`. Nothing is proved.
- `lake test -- /trash/3cab9bb/spec`:
  `counter-and-book/traces/clicked-up-up-down.jsonl`: 13 records agree with
  `counter-and-book`; the held-again traces agree (17 each).
- Refused by `lake exe tea-replay counter-and-book` (`/trash/030k/`, `make.py`
  writes the copies, `refused.out`): a shown text (line 3), a held class and a
  held place (line 2), a cause's url and place (line 5), a count and a held
  subscription inside an output (line 9), each as one divergence, and a message
  that cannot be read (line 11), by failing.
- Results: `TeaTrace/CounterAndBook.lean`, `TeaTrace/Spec.lean`, `claims.md`
  (TEA_REPLAY).
