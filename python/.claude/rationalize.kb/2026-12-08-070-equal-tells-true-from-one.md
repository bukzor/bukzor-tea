---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-08-064-one-equality-and-sources-as-values.md # its table's first four rows, and tree E (trash/064/E), which is ruled out
  - docs/dev/claims.kb/generalized-mvc.md # `grep -n -A20 PROGRAM_FRACTIONS`: the owner's ruling; read only
  - docs/dev/formalization.md # EQUALITIES, U_EQUAL, FAITHFUL_EQ; read only
  - typescript/README.md # "Two equalities"; and typescript/src for its `equal`; read only
  - python/docs/dev/claims.kb/design/principles/failure-is-loud.md
  - python/docs/dev/claims.kb/design/principles/kinds-are-counted-and-folded.md
  - python/docs/dev/claims.kb/design/architecture/an-event-is-a-value-of-its-own-class.md
  - python/tea/core/ # machine.py (is_value), run.py, changes.py
  - python/tea/record/ # wire.py, trace.py (`same`)
  - spec/README.md # every sentence on `==`, `≈`, `same`, hashing, and whole numbers
---

# The run's equality tells `True` from `1`

**Parent:** [the plan](../rationalize.md) (seventieth)

## Problem Statement

Python's `==` holds `True`, `1` and `1.0` equal, and a dataclass compares
its fields by it. The run and `Changes` compare by `==` and hashing, so
two faults are silent (064's table, rerun on a clean export at `c3f854b`):

- a view that goes from `Flag(True)` to `Flag(1)` is not shown;
- one subscription giving `Flag(True)` and `Flag(1)` at one event gives
  the program one message.

A binding in TypeScript or Lean has neither: there `true` is not `1`.

> [!@bukzor] 2026-12-08 (the ledger's PROGRAM_FRACTIONS): "may carry a
> float? yes. is it wise? no."

So 064's fix, comparing as the wire writes, is ruled out: it refused a
float in every run. Land instead an equality of the core's own that tells
values of different classes apart at any depth (`True` from `1` from
`1.0`), admits a float, and is otherwise `==`. Everything the run and
`Changes` compare or count once goes by it: views, held subscriptions,
sources, whatever they deduplicate. Find the plainest form; hashing must
agree with it. Decide and say what it holds of a tuple beside a list, of
two classes of one bare name (they differ, as today), and of `nan`.

Then say, in the spec, how the three equalities now stand: the run's;
the spec's `≈`; the trace's `same`. Fold what is now the same. Where the
run's and `same` both speak (no float, no two classes of one name), they
should agree; test that they do, over values built of every kind the wire
writes.

Tests, each seen failing first: the two faults above; a float carried and
compared; the agreement with `same`. No trace should change; if one does,
stop and report. Measure the six traces' replay time before and after
(064's `trash/064/scratch/bench.py`); more than 1.3x is a finding to
report before landing.

Then `python/README.md`, the ledger claim
`an-event-is-a-value-of-its-own-class.md` if it states `==`, and an item
on `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
saying what changed in `tea/core/` exactly, for the ports.

Report each spec sentence changed, old beside new.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` (but the one claim named) and `.claude/rationalize.md`;
`spec/**`.

## Steps

- [x] Red first: the two faults, a float, two nans, a tuple then a list (run
  and `Changes`), and the agreement with `same`; 8 failures seen.
- [x] `key` in `tea/core/machine.py`; `Run` keys messages and machines by it,
  `Changes` its view; `run_trace_test.py`'s `Misrunning` follows. Checks pass,
  153 tests; `traces.py` and `layering.py` leave `spec/` unchanged.
- [~] Bench: 2.82 ms before, 5.4 ms after (1.9x), over 1.3x. Making it cheaper.
- [ ] The spec; `python/README.md`; the claim; the todo item for the ports.

## Decisions

## Open Questions

## Final report
