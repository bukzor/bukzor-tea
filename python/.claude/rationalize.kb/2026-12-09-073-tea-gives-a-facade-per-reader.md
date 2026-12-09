---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `group()`: one rule for a group's facade, `hosting` as `testing`
- [x] `tea/hosting.py`, `tea/testing.py`, and their groups in `LAYERING`
- [x] The check holding code beside `tea/` to its facades, seen failing
- [x] Code beside `tea/` imports through the facades
- [x] `python/README.md`, `tea/tea.py`'s docstring; the spec's links (none moved)

## Decisions

- One rule: a module named for a group its layer declares is that group's
  (`fixtures.py` counts as `testing`). So `tea/host/hosting.py` stays host's own
  code, as `tea/host[hosting]` is undeclared; the cost is that a `testing.py`
  in a layer with no `[testing]` is its own code rather than reported.
- Which facade, by reader: `Give` and `Event` (a host module's signature;
  `web.py`, `web_test.py`) go to `hosting`; `Running` to `testing`, as the
  owner's GROUP_FACADE has it.
- Qualified use, `from tea import hosting, testing`, then `hosting.Host`, as
  `tea.Machine` reads.
- `loop` and `par`: a function of the facade, `testing.vocabulary(*modules)`,
  what a trace may hold with tea's own classes (`record.vocabulary(*modules,
  tea, par, loop)`), defined in `tea/testing.py`, the one module `tea[testing]`
  has. `fixtures`: the facade gives the five fixtures by name, and
  `testing.FIXTURES_KNOWN` for the held-again traces' vocabulary.
- `traces.HELD_AGAIN_KNOWN` stays (now `= testing.FIXTURES_KNOWN`): mealy-kernel's
  `docs/dev/mealy-kernel/TeaTrace/generate.py` names it.

## Open Questions

- `tea/testing.py` defines two names beside its re-exports; a facade elsewhere
  defines none. The alternative, a second module of `tea[testing]`, has no name
  the group rule gives but `fixtures.py`.
- Two vocabularies widen, unread by any trace: held-again's gains `InPlace` and
  `Placing`; `traces_test.py`'s counter place gains `Output`.
- A real host needs `Hold`, `Show`, `Read`, `SyncPerformer` (the README's
  example); `hosting` gives none, as nothing beside `tea/` names them today.

## Final report

Checks pass (basedpyright 0, ruff, 167 tests); `traces.py` leaves `spec/`
unchanged; no wire change. Four commits: facades and group rule; importers;
the outside check; README and `tea.py`'s docstring.

- `hosting`: `Event Give NOBODY Host Performer Performs`.
- `testing`: `Anywhere InPlace Mealy Output Run Running key step`; `HeldAgain
  HeldAgainWithinAnEvent Poke Position Tick`; `Script World play run`;
  `Divergence Held Record Showed Updated Vocabulary as_json from_json monitoring
  replay records`; defined: `vocabulary`, `FIXTURES_KNOWN`.
- Imports before: `tea.core.core` (ask_test, canvas_test, counter_test,
  run_trace_test, traces, traces_test, web, web_test), `tea.core` modules
  (traces, traces_test), `tea.core.fixtures` (run_trace_test), `tea.host.host`,
  `tea.host.testing`, `tea.record.record`, `tea.record.testing`. After: each
  file `from tea import [browser,] [hosting,] tea[, testing]` alone.
- Before the move the new check printed 73 lines, all of the form
  `traces_test.py:11: names tea.core.core, which a module outside tea/ names
  only through tea's facades`. `layering.py` prints README's listing, gaining
  `tea[hosting]: tea/core tea/host` and `tea[testing]: tea tea/core
  tea/core[testing] tea/host[testing] tea/record tea/record[testing]`.
