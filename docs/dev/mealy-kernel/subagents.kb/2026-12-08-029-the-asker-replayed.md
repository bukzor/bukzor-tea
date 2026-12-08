---
status: open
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

- [~] `TeaTrace/Wire.lean`: what a row's records hold (`InPlace`, an event that
  may be placed, a leaf subscription at such events, a row's view)
- [ ] `TeaTrace/Ask.lean`: the asker, and the pair of two
- [ ] `TeaTrace/Spec.lean`: `asker`, `askers`, their two traces
- [ ] changed records refused (`/trash/029k/`)

## Decisions

## Open Questions

## Final report
