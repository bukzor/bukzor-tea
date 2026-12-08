---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "The owner's rulings", last item; acceptance criteria
  - layering/policy.md # read only; "Applying it now" is what is stable enough to apply
  - python/docs/dev/claims.kb/design/principles/code-is-grouped-by-property.md
  - python/docs/dev/claims.kb/design/principles/the-program-is-the-reader.md
  - python/docs/dev/claims.kb/design/architecture/the-public-interface-is-tea-tea-py.md
  - python/docs/dev/claims.kb/design/architecture/every-binding-replays-the-traces.md
  - python/README.md
  - python/tea/ # every module's imports
---

# `tea/` cut into packages

**Parent:** [the plan](../rationalize.md) (sixty-eighth)

## Problem Statement

> [!@bukzor] 2026-12-08: "tentative suggestion: use new, separate packages
> where you want a strong assertion of separate-ness"

Three separations in `python/tea/` are relied on by other work and held
only by convention:

- the pure core (`machine`, `loop`, `run`, `changes`, `par`, `sampling`):
  what the Lean formalizes and what every binding ports;
- the record (`monitor`, `wire`, `trace`): what a binding implements to be
  checked by the traces under `spec/`;
- the host (`pump`, `host`, `clock`, `browser`): effectful, and checked by
  no trace.

Test support (`testing`, `fixtures`) and what a program is written with
(`tea/tea.py`) each draw from several of them. That grouping is read off
the import graph as it stood before unit 067; it is the coordinator's
guess, not a ruling. Find the cut the code supports, and say where the
guess was wrong.

Cut `python/tea/` into packages, one per layer, by `/layering/policy.md`,
"Applying it now": each layer a package with one facade; each edge a
submodule of the upper package named for the lower one, and the only thing
in the upper package that imports the lower; effectful library parts
named only at the composition root; a public interface that spans layers
a package of its own above them. Where the policy leaves a question open
(skip edges, how much an edge's submodule hides, aliases, exceptions),
choose and record the choice in Decisions with its reason.

Required of the result:

- A program still reads `from tea import tea` and `tea.Machine`
  (the owner's ruling, `the-public-interface-is-tea-tea-py.md`). What a
  host's author imports, and from where, is yours to settle; show the
  counter-and-book's and the canvas's hosts before and after.
- A check that fails on an import against the layering, run by the checks
  in `python/README.md`. Prefer a test of a few lines that reads the tree
  to a new dependency; if you take a tool, say what the test could not
  do. See it fail, on a forbidden import added and removed.
- Each layer's tests run without the layers above it: show it, by running
  each package's tests with the upper packages unimportable.
- A test stays the sibling of what it tests. No trace under `spec/`
  changes: `uv run python traces.py` leaves `spec/` as it is.
- No behaviour changes. Where a module holds code of two layers, cut the
  module; where a cut would need behaviour to change, stop and report it.

Then make true again what names the old layout: `python/README.md`,
`spec/README.md` if it names a module, the two architecture claims above,
and an item on
`python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
saying which package a binding ports and which the Lean formalizes.

Report: the layering as one line per package (its path, a colon, the
packages it may name); each module's old and new path; what the policy
did not answer for this tree, as a list for its authors; the scorer if
`measure/` runs (read only).

Do not open anything under `/layering/` but `policy.md`: that sprint is
making its own cut of this tree, blind to this one.

Another session edits `python/docs/dev/claims.kb/design/` now: touch only
the two claim files named above, by path.

**Scope (only these files):** this file; `python/**` except
`python/docs/dev/claims.kb/**` (but the two claims named) and
`.claude/rationalize.md`'s sections other than "Acceptance criteria";
`spec/README.md`.

## Steps

## Decisions

## Open Questions

## Final report
