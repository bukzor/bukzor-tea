---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Run the Python's own test: `tea/run_test.py`, 11 passed (python commit
      `fb14f39` last touched `run.py` and `run_test.py`).
- [x] Concrete types: events `Ev`, classes `Cls`, messages `Msg`, subscriptions
      `Subscr`, with a `Subscription` instance built from `eachOf` and
      `sampled`.
- [x] `monitor`, `stateAfter` and `given_at`, as the test's `Monitor` and
      `given_at`; the eight programs of the test's cases.
- [x] One `example` per case that pins `Run.step` or `begin`, checked by
      `decide`.
- [x] `lake build Tea.RunExamples` passes; `#print axioms` and a red check on
      two mutated expectations.

## Decisions

- Messages are watched by a `monitor` machine, not read from a view, because
  `FirstDoubled` drops a message its view does not show; every program is
  watched the same way.
- `Msg` and `Subscr` are this file's own types, not `Tea.Sample`, since `Sample`
  has no `DecidableEq`; a `Msg.sample` is a `Sample` of the time at an event.
- A tock is a tick: `Cls.holds .tick (.tock _) = true`, as `isinstance`.
- The two `it_refuses_a_*` tests pin assertions on values that are no value
  (identity-compared, unhashable, list-valued). Every Lean type has equality
  here, so they have no counterpart, and no example stands for them.
- Not added to `Tea.lean`, as briefed.

## Open Questions

None: `Run` gives what the Python gives in every case checked.

## Final report

- Python: `/python/.venv/bin/pytest tea/run_test.py`, run from `/python/`, 11
  passed.
- `Tea/RunExamples.lean` (new): 10 examples by `decide` -- 2 for `begin` (the
  run's first subscriptions, and the first output's), 8 for the cases: ticks and
  pokes together; a sample dropped at its turn; dropped though one taken up then
  gives it; each subscription held twice; a sample held or dropped by the
  message before; a sample taken at every event; no event of a class it no
  longer holds; a sampled taken up at a reading having seen none. In every one
  `Run` gives the Python's messages, in the Python's order.
- Not covered: the two `it_refuses_a_*` tests (above).
- `lake build Tea.RunExamples`: passes on Lean 4.36.0 (2026-12-08). A full
  `lake build` stops at `Tea/RunTerm.lean`, another unit's file in progress.
- `#print axioms` on the ten examples, named in a scratch file
  (`/trash/runex/Named2.lean`): `propext` for nine (from `decide`), none for
  one.
- Two expectations changed in a scratch copy (`/trash/runex/Mut1.lean`,
  `Mut2.lean`) make `decide` fail with "proved ... is false", so the examples
  can fail.
- `claims.md`: no claim touched.
