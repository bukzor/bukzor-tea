---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - docs/tea.md # what the library is, and what differs from the Python on purpose
  - Tea/Changes.lean # read only
  - Tea/Machine.lean # `Output`; read only
  - /python/tea/changes.py
  - /python/tea/changes_test.py
  - /python/tea/pump_test.py # the test named below
---

# Check `changes` and `effects` against the Python's

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/Changes.lean` defines `changes` and `effects`, written from
`/python/tea/changes.py` and from what `/python/tea/pump.py` performs. Nothing
checks either.

Write `Tea/ChangesExamples.lean`: each case of `/python/tea/changes_test.py`,
and the order pinned by
`pump_test::it_holds_and_shows_as_a_call_does_before_it_performs_what_it_caused`,
as an example checked by `decide` over small concrete types: the same outputs
in, the same `Hold`, `Show` and causes out, in the same order. Add cases the
Python's tests lack where the definition has a branch none of them reaches (the
same sources in another order; the same view again; sources named twice), taking
the expected value from the Python by a script under the repo-root `trash/017/`,
run with `/python/.venv/bin/python` from `/python/`. Report the script and its
output.

Do not add the file to `Tea.lean`: report, and the kernel session imports it.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a statement outside your file list. If the Lean
  gives otherwise than the Python, do not mend it: stop and report the case,
  with both results. That is the finding worth most.
- Check with `lake build`. No `sorry` in your files at the end.
- Other units work on other files at the same time: touch no file but yours.

**Scope (only these files):** `Tea/ChangesExamples.lean` (new); this file's
sections below.

## Steps

- [x] Read the Python and the Lean
- [x] Script `trash/017/cases.py` run from `/python/`:
      `PYTHONPATH=. .venv/bin/python ../trash/017/cases.py`; output in
      `trash/017/output.txt`
- [x] `Tea/ChangesExamples.lean`: 11 examples by `decide`
- [x] `lake build Tea.ChangesExamples` passes (Lean 4.36.0)

## Decisions

- `Effect` has no `DecidableEq`, and `Changes.lean` is not mine: the file adds
  `deriving instance DecidableEq for Effect` locally.
- `sources` is a concrete `sourcesOf` (flatten, `eraseDups`), as `sources_of`;
  `Sampled` names its reading, then where it is taken.
- `show` is a keyword, so the examples write effects as `H`, `Sh`, `Ca`.
- The pump's order is checked on `effects` alone: a call's hold and show come
  before its causes (`pump.py` lines 115-121).

## Open Questions

None. Every case gave the same in the Lean as in the Python.

## Final report

- Result: all 11 examples pass; the Lean and the Python agree on every case. No
  `sorry`; no definition changed.
- Cases: both of `changes_test.py`; the pump's order; and, from the script, the
  same sources in another order, the same view again, a changed view only, a
  source named twice (two ways), no subscriptions, a source dropped then named
  again, and causes at an output that changes nothing.
- Not added to `Tea.lean`; the kernel session imports `Tea.ChangesExamples`.
- Files: `Tea/ChangesExamples.lean`; `trash/017/cases.py`,
  `trash/017/output.txt` (gitignored).
