---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - /docs/dev/formalization.md # the account the library states; read the claims the brief names
  - Mealy/Machine.lean # `TraceEq`, `Bisim.sound`, `TraceEq.of_map`, `bisim_iff_traceEq`
  - Tea/Run.lean # read only
  - Tea/Subscription.lean # read only
  - /python/tea/run_test.py # the cases
  - /python/tea/run.py
  - /python/tea/fixtures.py
---

# Check `Run` against the Python's pinned cases

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/Run.lean` defines `Run`, written from `/python/tea/run.py`. Nothing yet
shows the two agree. Write `Tea/RunExamples.lean`: for each test of
`/python/tea/run_test.py` that pins what `Run.step` or `begin` gives (each
subscription held twice; a message given once; a sample dropped at its turn,
though one taken up then gives it; the others), the same program and events in
Lean, and an `example` checked by `decide` or `rfl` (or `#guard`) that `Run`
gives the same outputs. Small concrete types for events, messages and
subscriptions, with an instance of `Tea.Subscription` built from `eachOf` and
`sampled`; where a test uses a subscription of its own, define its machine.

Do not add it to `Tea.lean`: report, and the kernel session imports it.

Where `Run` gives otherwise than the Python, do not change `Tea/Run.lean`: stop
and report the case, with both results. That is the finding worth most. Run the
Python's own test first (`/python/.venv/bin/pytest tea/run_test.py` from
`/python/`) and report it.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a theorem's statement. If one is false or cannot
  be proved as stated, stop and say so in Open Questions, with the
  counterexample or the obstacle: that is the finding worth most.
- Helper lemmas may be added in the file. Each one's statement reads as a true
  sentence about the thing (`CLAUDE.md`, working rules 10 and 11): prefer more,
  simpler lemmas to one dense proof.
- Check with `lake build`. End with no `sorry` in the file, and report the
  output of `#print axioms` for each theorem named (run it in a scratch file
  under the repo-root `trash/`, not in the library).
- Other units are proving other files of `Tea/` at the same time: touch no file
  but yours.

**Scope (only these files):** `Tea/RunExamples.lean` (new); this file's sections
below.

## Steps

## Decisions

## Open Questions

## Final report
