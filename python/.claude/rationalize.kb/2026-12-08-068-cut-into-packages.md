---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `Started` to its own module; the core's tests off the monitor and host
- [x] `git mv` into `tea/core/`, `tea/record/`, `tea/host/`; test support cut by layer
- [x] Facades and edges; `layering.py` and its test; the docs, claims and todo

## Decisions

Each [!DRAFT] agent-authored 2026-12-08, vetoable.

1. Where the guess was wrong. `clock` and `Started` are the core's: the host names neither, and the core's tests, its fixtures and every trace hold both. `browser.py` is in no layer: it names nothing, nothing in `tea/` names it, and programs import it (the README's exception). The record's code needs only `machine`, but its tests need the core, so `record: core`. The host's tests watch a program across a failure with the monitor, which no state-kept wrapper can, so `host: record`. Test support spanned all three and is cut by layer.
2. Skip edges allowed, each declared (`host/core.py` beside `host: record: core`), against the owner's lean "none": without them the record's facade would carry the core's names to the host, a line that reads false; a declared skip is the transitive relation made explicit. The public `tea.py` draws from each layer it needs, as the policy says it may.
3. An edge re-exports just the names its layer uses, `X as X`: no new type and no alias, as no value crosses with an invariant the other side's type lacks.
4. A facade exports by name what is named outside it; whole, its test support (`fixtures`, `testing`) and the core's `loop` and `par`, which `wire.vocabulary` reads by module: the core's facade cannot stand in, as it names `Running`, as the canvas does.
5. Hosts, tests and tools outside `tea/` name a layer's facade directly: the owner's 026 keeps them out of `tea.py`.
6. Tests changed only in how they watch: `run_test.Keeping` for a monitor; `par_test` steps the run itself; a row's unperformed cause moved to `test_host_refused.py`. `host.py` is `hosting.py`, as `host/host.py` is the facade.

## Open Questions

What the policy did not answer for this tree, for its authors:

- An edge submodule and a nested universe of one name collide: `tea/core.py` beside `tea/core/`. So `tea.py` imports its layers directly.
- Tests: the core's fixtures reach the host's tests through `host/core.py`, so the host's own code loads them. A test-only edge is unexpressed.
- A universe of two audiences (programs; hosts and tests) has one facade by rule; here `tea.py` serves one and the layer facades the other.
- The meaning axis: `Each`, `Sampled`, `Placing` and `Performer` tell a program's events apart by `isinstance` on `object`, the policy's "breach", by the owner's design of subscriptions. Not changed: behaviour.
- Capabilities: the monitor's `ContextVar` is an effectful library part below the root, the sink handed in by `monitoring`. Not changed, and not checked.

## Final report

Checks: basedpyright 0, ruff clean, pytest 133 passed (125 + 8 of the layering); `traces.py` leaves `spec/` unchanged; no wire change. Each layer's tests pass with the layers above unimportable (a meta-path blocker, `trash/068/below.py`): core 41, record 14, host 24; the host's fail with the record blocked. The check failed on `from ..record.record import Monitor` added to `tea/core/run.py`, and passed once it was removed. Scorer (`measure/out/main.js score`, read only): 85 parts, total 474, before and after.

The layering (`uv run python layering.py`):

    tea: tea/core tea/record
    tea/core:
    tea/host: tea/core tea/record
    tea/record: tea/core

Old to new: `tea/{machine,loop,run,changes,par,sampling,clock,fixtures}.py` and the new `started.py` to `tea/core/`; `tea/{monitor,trace,wire}.py` to `tea/record/`; `tea/pump.py` to `tea/host/`; `tea/host.py` to `tea/host/hosting.py`; `testing.py` to `tea/host/`, less `gives` (`tea/core/testing.py`) and `records` (`tea/record/testing.py`); the doubler to `tea/host/fixtures.py`. Tests follow. New: the facades, the edges, `layering.py`.

Hosts, counter-and-book's (`traces.py`) and canvas's (`canvas_test.py`): `from tea.host import NOBODY, Host, Performer`, `from tea.run import Running`, `from tea.testing import World, run, play` became `from tea.host.host import ...`, `from tea.core.core import Running`, `from tea.host.testing import ...`. Programs unchanged.

Owed elsewhere (on the formalization todo): the ledger's and kernel docs' `python/tea/<module>.py` paths.
