---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Parent.lean # `parent`, and the subscriptions a parent holds; not yours to change
  - TeaTrace/Canvas.lean # the canvas, written by hand
  - TeaTrace/Wire.lean
  - TeaTrace/Spec.lean # where the canvas is a program of the replay
  - /trash/2fce49f/python/canvas.py # the Python's canvas, written with `Parent`; read only
  - /trash/2fce49f/python/tea/derived/parent.py # read only
---

# The canvas written with a parent

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

Since `2fce49f` the Python's canvas is
`CANVAS = tea.Parent(tea.MachinePair(...), holds=, handed=, shows=)`.
`TeaTrace/Canvas.lean` still writes it by hand: its own `Message` and `Sub`
types, a `Canvas` structure and its four functions. Rewrite it with
`Tea.parent`, each definition beside the Python it transcribes, as the file does
now.

- The canvas's messages become `Own ⊕ PM` and what it holds `Uo ⊕ U`, with the
  `Subscription` instance of `Tea/Parent.lean`; what is no longer needed of the
  hand-written types and instances goes.
- The wire is unchanged: a message of its own, a placed one, and a subscription
  are written as they are now. No trace changes, so every record must still
  agree.
- If `Tea.parent` or its instance cannot serve the canvas as it stands, stop and
  say what is missing in Open Questions; do not change `Tea/Parent.lean`.

Done when `lake build` and `lake test` pass with no `sorry`, and
`TeaTrace/replay-generated.sh /trash/bf40k/generated` prints, for `canvas`, 9490
of 9490 records in 200 of 200 files (and the other five programs as before; the
total is 66222 of 66222). Report the canvas file's lines before and after.

**Scope (only these files):** `TeaTrace/Canvas.lean`; `TeaTrace/Spec.lean` and
`TeaTrace/Wire.lean` only where the canvas's types force it; `/trash/036k/`;
this file's sections below.

## Steps

- [x] Rewrite the canvas section of `TeaTrace/Canvas.lean` with `Tea.parent`
- [x] `lake build`, `lake test`, `#print axioms`, generated replay
- [x] Commit

## Decisions

- The canvas's own message is a structure `TimeAtKeyDown` (`reading`, `key`),
  its own subscription `OwnSub` with one constructor, shaped as `ClockSub` is:
  `Tea.parent` needs `DecidableEq` of both, which the derived sum gives.
- `Sub` is the abbreviation `OwnSub ⊕ Σ i, (Parts i).U`; the subscription
  instance is `Tea/Parent.lean`'s, unchanged.
- The wire: `Wire (α ⊕ β)` in `TeaTrace/Wire.lean` writes each side as itself
  (Python's `A | B` is untagged), and `Canvas.lean` gives the row's
  subscriptions their `InPlace` writing as an instance on `Σ i, (Parts i).U`.
  The written JSON is the same as before; every record agrees.
- `Canvas`, `Canvas.parts`, `Canvas.machine`, `Message`, `Message.ofSampled` and
  the instances on the hand-written `Sub` are gone; `handed`, `shows` and
  `canvas` are each beside their Python.

## Open Questions

None.

## Final report

All run on Lean 4.36.0, 2026-12-08.

- `lake build` passes; no `sorry`.
- `lake test`: every law agrees; the seven traces under `/spec/` replay, the
  canvas's 21 of 21 and 19 of 19.
- `#print axioms` (`/trash/036k/Axioms.lean`) of `Canvas.canvas`, `running`,
  `wiring`: `[propext, Classical.choice, Quot.sound]`; no `sorryAx`.
- `TeaTrace/replay-generated.sh /trash/bf40k/generated`: canvas 9490 of 9490 in
  200 of 200 files; asker 13350, askers 13674, counter-and-book 10694,
  held-again 9090, held-again-within-an-event 9924, each all agreeing in 200 of
  200; total 66222 of 66222.
- `TeaTrace/Canvas.lean`: 469 lines before, 414 after.
- Beyond the brief's file list: `../claims.md`, whose replay claim called the
  canvas "a parent written by hand", now says `Tea.parent`.
