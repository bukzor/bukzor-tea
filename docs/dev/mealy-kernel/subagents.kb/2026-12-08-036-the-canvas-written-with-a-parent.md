---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
