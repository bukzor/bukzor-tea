---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - layering/probe-and-cases.kb/CLAUDE.md
  - layering/policy.md
  - layering/benefits.md
  - layering/python-claims.md
  - layering/kids-finance.md
  - layering/python-strict.md
---

# Kids' finance: lowered into Python, and its change event run

**Parent:** <https:../probe-and-cases.md> (wave 1)

## Problem Statement

Kids' finance is one of the policy's two small cases. It is a model on
paper, so no layer in it has ever cost anything, and its change event (the
family moves to a country with other coins) has never been run. Lower it
into Python and run the event (LOWERED, FOREIGN_IN_CASES). The reader is the
owner, who wants measured costs to set against the policy's benefits, most
of all for the open question of when a layer should hide a lower layer's
type (HIDING, PASS_OR_WRAP, INTERPRET).

Build it under `layering/kids-finance.d/`, small and plain:

- **The layers of the page's model**, as the policy now names them: strict
  layers under `bkz.strict`; the bank as somebody else's system, so a
  binding under `bkz.bindings` with opening an account as a request, and a
  world-side interpreter (BINDINGS, PAIR in `python-claims.md`). Stand in
  for the bank with a tiny foreign module of your own, outside the three
  namespaces. A layer is declared as the Python claims say (DIST, DEPS),
  with tests and test support as dependency groups (TEST_DEPS). If a
  distribution per layer proves too costly to build in the hour, say what it
  cost, fall back to one that still declares each layer's edges, and record
  it: that cost is a finding (CHEAP, LAYER_COST).
- **Tests** per layer that run with nothing above the layer and no effect
  performed (the benefit TESTED_BELOW).
- **A check** that an undeclared import fails. `python-strict.md` and its
  `configure.py` show one way with basedpyright; reuse it if it fits in the
  time, and otherwise say what is unchecked.
- **The change event, run twice** from the same starting commit: once with
  lower types passed on through the layers between (an IOU carries
  `money`'s Amount), once with those layers giving opaque types of their
  own. For each: the files and lines touched by the move to other coins,
  which layers were untouched, and what the wrapping cost before any change
  came (types, conversions, lines). Keep both variants in the tree, side by
  side, so the diff can be rerun.

Then rework `layering/kids-finance.md`, whole, to say what holds now: the
model, the measured costs in one table, each claim they bear on by label,
for and against, and what the policy didn't answer. Keep its earlier
findings where still true; `policy.md` cites them. One script,
`layering/kids-finance.d/check.sh`, reruns the tests, the check and the two
diffs' counts.

Decided for you: own types by name (OWN_TYPES): no layer re-exports
another's type; a signature may mention a declared lower layer's type.
`typing.NewType` is transparent to the checker, so a wrap that is meant to
contain a change is a class of the layer's own.

**Scope (only these files):** `layering/kids-finance.md`,
`layering/kids-finance.d/`, this file.

## Steps

- [x] The model's layers as distributions, passing lower types on, with tests
- [x] The checker config from the declarations, and a negative check
- [x] The wrapping variant from the same start
- [x] The move to other coins, in each variant
- [x] `check.sh`, and the page reworked

## Decisions

- **The move is to Japan.** It changes coins, bills, the currency and the
  unit (yen have no minor unit), so it reaches Amount, the type the brief
  names. A move to the euro would leave Amount's unit alone and reach less.
- **Amount's field is renamed `cents` to `yen`**, since a field named cents
  that holds yen reads false (READS_TRUE). Test names and constants that
  named a US coin (`DOLLAR`, `test_a_nickel_...`) were renamed for the same
  reason; that is part of the move's measured cost.
- **The layers between are iou and store.** They are the ones that pass
  money's Amount on. The strict bank gives out only the binding's types,
  which the move doesn't touch, so it is the same in both variants.
- **Each opaque type has an exit, `in_money()`.** The child and the parent
  declare money themselves and need an Amount back (worth adds jars to
  claims; the bank takes an Amount). Without an exit the wrapping variant
  can't be written.
- **A test layer sees its tested layer and its `test` group, nothing else**
  (DEPS: only direct edges count), so each group repeats its layer's list.
- **The root, `family`, is an unrestricted distribution outside `bkz.*`**
  (STRICT_ONLY). The foreign bank, its binding and its interpreter have no
  tests of their own; the root's test performs the requests on an in-memory
  bank.
- **The checker is a fresh `layers.py`, not `python-strict.d/configure.py`**:
  it reads each `pyproject.toml` (DECLARED_ONCE) where that one has a dict,
  and gates six effectful standard-library modules, not every one.

## Open Questions

- Would a change to Amount's operations, not its representation (two
  currencies held at once), make wrapping pay? Not run; the exits suggest
  not.
- Is the result an artifact of a money that hid its representation well?
  Only bank read `.cents`. A model whose upper layers read the field would
  have broken more, in both variants alike, unless wrapping also hid it.

## Final report

`check.sh` exits 0: 28 test runs pass (7 layers by 4 trees), the four trees
type-check clean, the negative check reports all five planted imports, and
the uv workspace installs the child with only what it declares.

Results live in `layering/kids-finance.md`: wrapping cost 45 lines and five
classes and contained nothing; both variants took the same 70 errors and the
same 87-line repair.

Deviations: the checker is a new `kids-finance.d/layers.py`, which reads the
`pyproject.toml` files, not the probe's `configure.py`; the bank's strict
layer is not wrapped (Decisions). Nothing fell back: a distribution per
layer fit the hour.

Would simplify: the four trees share most files; the `after` trees could be
patches, if a diff that `diff -r` can't rerun is acceptable.
