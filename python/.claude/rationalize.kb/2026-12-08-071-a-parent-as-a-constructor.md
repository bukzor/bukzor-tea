---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Scratch at `577543c` (`/trash/071/first-python/`), then re-copied at `8e89f4a`, where 071-landed's class form stands: `/trash/071/head/` (it) and `/trash/071/K/` (the constructor)
- [x] `K` passes every check; each parent test seen failing by mutation, the type pin by a wrong pin
- [x] Scored (`/trash/071/score/`, `measure/` read only); landed, replacing the class form

## Decisions

- One `Parent`, a frozen `@final` dataclass, `Parent(parts, *, holds, handed, shows)`;
  keyword-only so each function is named where it is given. Its six type
  parameters are the library's alone: no program writes them.
- Home: a layer of its own, `tea/derived/` (facade `derived.py`, edge `core.py`),
  named for what it holds: what is defined from the core and adds no law.
- The canvas is a value, `CANVAS = tea.Parent(...)`, not a class: the tests'
  variant canvas reuses `CANVAS.holds` and `CANVAS.handed`, and `traces_test`'s
  hand-written `Unwrapping` became a parent too (a second, test-only, user).
- No names for places: the row, `MachinePair(clock, help)`, is four lines above
  in the same expression, and a swapped index is refused (the parts' types
  differ). `Caused` is never said.
- `handed` is a lambda: a `def` loses the places' literal types (`Placed(0, x)`
  infers `Placed[int, ...]`), and so needs the return annotation the class
  form has, `-> Sequence[PartMessage]` with `PartMessage` spelled.

## Open Questions

- A parent with no messages of its own cannot infer `Own`: its `holds` must be
  a typed `def` (`-> Sequence[tea.Subscription[Never]]`); `traces_test.py`'s
  `nothing`. A default `Own = Never` does not help: pyright leaves it Unknown.
- Owed, out of scope: `.claude/rationalize.md` criterion 32 names
  `tea/core/parent.py` and `CLOCK`/`HELP`; `python/docs/` PARENT_COMBINATOR.

## Final report

Checks at the landing: basedpyright 0, ruff clean, pytest 160 passed;
`traces.py` leaves the traces unchanged. `layering.py` prints
`tea: tea/core tea/derived tea/record`, `tea/derived: tea/core`, the rest as before.

| | class form (`8e89f4a`) | constructor |
| --- | --- | --- |
| wiring lines / canvas | 61 / 205 | 20 / 164 |
| types the author writes | 6 aliases and places, a 5-parameter header | none |
| score, wiring | 29 (`Canvas.*`) | 0 as scored; 20 wrapped in a `def` (the scorer skips module-level code) |
| score, `Parent` / total | 31 / 637 | 25 / 604 |

The checker refuses each fault, one error each (`tea/derived/test_parent_refused.py`):
a message at a place a part does not take, or past the row's end; one in no
place; a view index past the row; a view read as what it is not. The first two
are reported at `parts`, not at `handed`: pyright widens the message type to
admit the lambda's, then refuses the row.

Strongest case against: `handed` is a lambda with a walrus in a conditional, the
densest line in the canvas; a misplaced message is reported three lines from its
cause; and the scorer cannot see the wiring at all.
