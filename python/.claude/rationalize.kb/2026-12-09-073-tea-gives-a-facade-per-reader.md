---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - layering/policy.md # INSIDE, OWN_INSIDE, GROUP_FACADE, ONE_NAME, SPAN, PROMISE; read only
  - layering/layers-within-layers.md # "What would change", and "Open"; read only
  - python/layering.py
  - python/layering_test.py
  - python/README.md # the layers, and how a host, a test or a tool imports
  - python/tea/tea.py
  - python/tea/ # each layer's facade
---

# `tea` gives a facade per kind of reader

**Parent:** [the plan](../rationalize.md) (seventy-third)

## Problem Statement

The owner ruled on 2026-12-09 (`/layering/policy.md` at `83c25c5`):

- INSIDE: a layer's inside is the layers it holds, hidden from everything
  outside it: an inner layer is reached from outside its holder only
  through the holder's facades.
- GROUP_FACADE: a layer gives one facade per kind of reader. "In
  `python/tea`: `tea.py` for writing a program, one facade for running one
  (from `host`) and one for testing one (`replay`, `Running`)".
- ONE_NAME: from outside a layer, each type it gives out has one name, the
  one its facade gives. `traces_test.py`'s `tea.core.core.Machine` is the
  breach that shows it.
- OWN_INSIDE: a type made anywhere inside `tea` is `tea`'s own, so its
  facades may give it out with no newtype.

So `tea/core`, `tea/derived`, `tea/record` and `tea/host` are `tea`'s inside.
Code beside `tea/` (`web.py`, the programs and their tests, `traces.py`,
`traces_test.py`, `run_trace_test.py`) names them directly today. Land:

1. Two facades of `tea`'s own, beside `tea.py`: `tea/hosting.py` and
   `tea/testing.py`, so `from tea import hosting, testing`.

   > [!@bukzor] 2026-12-09, of those two names: "good recommendations. yes.
   > and the facades have matching depdency-groups if/as needed, of
   > exactly-equal name."

   So where a facade needs edges `tea.py` does not have, it is the facade of
   a group of `tea`'s, declared in `LAYERING` under exactly its name:
   `tea[hosting]` for `tea/hosting.py`, `tea[testing]` for
   `tea/testing.py`, each with just the edges it uses. A facade that needs
   none declares no group. Today `group()` reads any module named `testing`
   as its layer's `[testing]`; make the rule one rule for both names.

   One for running a program (what a host's writer
   names: `Host`, `Performer`, ...), one for testing one (what a test or a
   tool names: `play`, `run`, `Script`, `replay`, `Running`, the records,
   the vocabulary, ...). Each gives out exactly what code beside `tea/`
   names today, and no more; a name already in `tea.py` stays there alone
   (ONE_NAME). What each needs is read off the imports, not guessed.
2. Every module beside `tea/` names `tea` only through `tea.py` and the two
   facades. Where one reaches a module whole (`loop`, `par`, `fixtures`,
   for a vocabulary or a shared fixture), find the plainest way it can
   stop: a facade that gives what it needs, or a function of the facade.
   Say what you chose for each.
3. `layering.py` holds code beside `tea/` to `tea`'s facades: it may name
   `tea.py`, the two facades and `tea/browser.py`, and nothing inside.
   See the check fail on `traces_test.py`'s `tea.core.core.Machine` before
   the change. The inner facades stay as they are, for readers inside.

No behaviour changes: no trace (`uv run python traces.py` leaves `spec/`
unchanged), no wire, nothing in `tea.py` (its re-exports stand). Then
`python/README.md`'s paragraph on who imports what, and the spec's links
if a path a reader is told to import moves.

Report: each facade, whole; the imports beside `tea/` before and after,
by file; what `layering.py` prints; anything the rulings did not decide.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` and `.claude/rationalize.md`; `spec/README.md`'s links.

## Steps

## Decisions

## Open Questions

## Final report
