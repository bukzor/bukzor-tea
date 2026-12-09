---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
