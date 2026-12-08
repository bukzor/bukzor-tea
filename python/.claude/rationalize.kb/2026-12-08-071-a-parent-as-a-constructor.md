---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-08-069-the-canvas-wiring-probed.md # and trash/069/C/python/tea/core/parent.py, trash/069/{N,C}/python/canvas.py
  - python/.claude/postbox/from/typescript-port/2026-12-08-the-canvas-wiring-by-position.md
  - python/canvas.py
  - python/canvas_test.py
  - python/tea/core/par.py # how MachineParallel says its type by `__new__` overloads, pinned by assert_type
  - python/tea/tea.py
  - python/layering.py # and python/README.md on the layers
  - python/docs/dev/claims.kb/design/architecture/a-parent-is-written-with-a-combinator.md
  - python/docs/dev/claims.kb/design/principles/the-program-is-the-reader.md
  - python/docs/dev/claims.kb/design/principles/types-carry-the-bounds.md
---

# A parent, as a constructor

**Parent:** [the plan](../rationalize.md) (seventy-first)

## Problem Statement

Probe 069's `tea.Parent` was priced as "a new kind in the core" with a
header of six type parameters. The owner, 2026-12-08, of that price:

> [!@bukzor] "really? seems like it should be representable as an outer
> Machine? No? or have tea.parent as a higher-order constructor?"

They are right on the first: 069's `Parent` is a `tea.Machine` written
only with `Machine`'s public interface. It needs nothing of the run, adds
no law, and changes no trace; the formal account can define it and need
not take it as given. So it belongs above the core, not in it.

Build the second, and land it if it holds up: a constructor that takes
the row and the author's functions and gives a machine, as
`MachinePair(a, b)` takes parts and gives one. The types are then said
once, by the arguments, and the six-parameter header goes. The canvas
would read, roughly:

    CANVAS = tea.Parent(
        tea.MachinePair(clock, help),
        handed=...,   # its own message, as placed messages for the parts
        holds=...,    # its own subscriptions
        shows=...,    # its view, of the parts' views
    )

The names and the shape are yours to better: read each line of the
canvas's wiring into English as its reader. Whether the canvas stays a
class with `clock`, `help` and `bindings`, or becomes a value built by a
function of them, is part of the question; `canvas_test.py` builds
canvases of other parts.

Find out, and report plainly:

1. Does the checker infer every type from the arguments, with no
   annotation the author must repeat, and refuse: a `handed` that places
   a message a part does not take; a `shows` that reads a view the parts
   do not give; a place past the row's end? Pin the inferred type with
   `assert_type`, as the row's is. If inference fails, say exactly where,
   and what the least annotation is.
2. Where it lives. It uses only the core's public interface, so try it as
   a layer of its own above `tea/core` (or the plainest home the layering
   check admits), exported by `tea/tea.py`. Say what `layering.py` prints.
3. With it, do names for the places (069's `N`: `CLOCK`, `HELP`) still
   earn their lines in the canvas, and does `Caused` still need saying?

Land it only if the canvas's wiring is plainly better to its reader than
`HEAD`'s and than 069's `C`; otherwise stop, leave the real tree as it
is, and report why. If landing: the canvas rewritten with it, its tests,
no trace changed (`uv run python traces.py` leaves `spec/` unchanged), a
paragraph in `spec/README.md`'s "Composition" that defines it from a row
(a definition, no new law), `python/README.md`, and an item on
`python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
saying it is derived and that a binding needs it only to write the canvas
the same way.

Report: the canvas's wiring before and after, whole; wiring lines and the
scorer (`measure/`, read only); what the checker refuses; the strongest
case against.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` and `.claude/rationalize.md`; `spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
