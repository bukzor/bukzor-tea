---
managed-by: Skill(llm-subtask)
status: done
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
  `Changes` its view; `run_trace_test.py`'s `Misrunning` follows.
- [x] Bench (clean export of `1993c0f` beside the tree): 2.85 ms before,
  first 5.4 ms (1.9x); with the partless classes keyed first and field names
  read once per class, 3.57 ms (1.25x).
- [x] `par_test.py`'s `listed` folded into `key`; the spec, `README.md`, the
  claim, the todo item.

## Decisions

- One function, `key`, not an `equal` beside it: the run must hash, `Changes`
  only compare, and keying makes hashing agree by construction (the
  TypeScript's shape).
- A tuple and a list are equal: lists are no values, so this reaches only
  views, and it folds `≈` ("sequences compared as sequences") into the run's
  equality, as a binding with one sequence type has it. A set and a frozenset
  likewise. A dict is compared by items, so a view holding one tells `True`
  from `1` too.
- `nan` is equal to itself: an equality must be reflexive for "once". The
  TypeScript's `key` agrees; it refuses `NaN` as a value, the Python does not.
- Two classes of one bare name differ, a class being equal to itself alone.
- `same` kept as JSON text: a trace is data, and a binding's replay cannot
  share class identity. Not taken: `same` as `key(encode(a)) == key(encode(b))`.
- Sources stay compared as sets of classes: a class is equal to itself alone
  under both.
- Fixed in passing: the spec's wire examples still wrote a class as a string.

## Open Questions

- A frozenset, set or dict branch is no wire kind; kept as "at any depth" for
  values a program may carry untraced. Vetoable as beyond the criteria.

## Final report

All four checks pass, 153 tests; `traces.py` and `layering.py` leave `spec/`
unchanged. The wire did not change. Bench 1.25x, under 1.3x.

Spec sentences, old then new (`spec/README.md`):
- "compared by `==`, and hashable (`is_value`...)" then "compared by its key,
  and hashable (`is_value` and `key`...)", plus a sentence saying when two
  values are equal.
- "the run gives each message once, by `==` and hashing" then "by its key".
- `≈`: "Equal is `==`, with sequences compared as sequences: a tuple and a
  list of equal items are equal" then "equal as values are".
- "Its records may still differ: `≈` takes `True` for `1`, which a trace
  writes apart" then "nor to its records: what is equal is written the same".
- `same`: added that it holds equal what the run does, but two classes of one
  bare name, and writes no float.
- The TODO: "Whether an end-user's program may carry a fraction is
  undetermined" then the ruling of 2026-12-08, and FLOAT_IN_TRACE open.
- Run item 4: "nothing tells apart what `==` holds equal" then "what is
  equal"; item 5: "the kernel's with `==`" then "with the run's equality";
  "tells `True` from `1`" then "tells a tuple from a list of the same items".
- Item 6: "Tested, outputs equal as sequences, by" then "Tested by".
- Wire examples: `"source": "Ask"` then `"source": {"Ask": null}` (three).
