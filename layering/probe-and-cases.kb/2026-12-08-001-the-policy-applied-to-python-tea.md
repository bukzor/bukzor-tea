---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - layering/probe-and-cases.kb/CLAUDE.md
  - layering/policy.md
  - layering/benefits.md
  - layering/python-claims.md
  - layering/python-tea.md
  - python/.claude/rationalize.kb/2026-12-08-068-cut-into-packages.md
  - python/README.md
---

# `python/tea`: the policy applied to it

**Parent:** <https:../probe-and-cases.md> (wave 1)

## Problem Statement

`python/tea` was cut into layers by hand by another session (unit 068 in the
required reading), from an earlier reading of the policy. The policy has
moved a long way since. Apply it as it now reads to the tree as it now is,
on paper, and argue each difference from the tree's own cut by the claim
that forces it (PROBE). The reader is the owner, who will decide from your
page which differences the Python should take and which indict the policy;
and the coordinator, who will point the Python's session at the changes.

You change nothing under `python/`. The result is the page
`layering/python-tea.md`, rewritten whole to say what holds now. It has the
start of this study; keep what is still true of it.

The page should give, findings first:

- **The layering the policy asks for**, in the listing format of
  `policy.md`, "Declaring a layering": each layer, and for each whether it is
  strict, a binding, or world-side (NAMESPACE, BINDINGS, STRICT_ONLY); its
  test layer and any test-support layer as groups (TEST_LAYER, TEST_SUPPORT);
  nesting (NESTING).
- **Each difference from the tree as it is**, one row each: what the tree
  does, what the policy asks, the claim that forces it, what the change
  would cost in files and lines touched (estimate; name the files), and your
  judgement of whether it is worth it. Expect at least these: the edge files
  (`host/core.py` and its like) against STRICTIFY's "no layer keeps a module
  per edge"; fixtures in shipped modules against TEST_SUPPORT; re-exported
  names against OWN_TYPES; every direct standard-library import against
  ONLY_LAYERS and BINDINGS, listed by module with which need a binding and
  which are prelude; the monitor's `ContextVar` and any other effect below a
  root against REQUESTS; `isinstance` on `object` in subscriptions against
  GRADES.
- **The `isinstance` difference priced.** It is the owner's own design and
  the policy calls it the breach. Say what the design gets from it, what the
  policy's alternative would look like in this code (sketch the types), and
  what it would cost. Do not pick a winner; give the owner what a ruling
  needs.
- **Which benefits of `benefits.md` the tree has today**, and which it would
  gain from each difference. A difference that buys no listed benefit is a
  finding against the policy.
- **What the policy didn't answer** for this tree.
- **A list for the Python's session**: the changes you judge worth making,
  ordered, each self-contained.

Check what you assert about imports by measurement, not by reading alone: a
short script that lists each module's imports by layer is in scope. One
script, `layering/python-tea.d/check.sh`, reruns every measurement the page
cites.

**Scope (only these files):** `layering/python-tea.md`,
`layering/python-tea.d/`, this file.

## Steps

- [x] Read the policy, its benefits and the Python lowering; read `python/tea` at `4399688` (repo `2e441fc`)
- [x] `python-tea.d/measure.py` and `check.sh`: imports by layer, stdlib, re-exports, fixtures, `isinstance`, ambient state, lines
- [x] `python-tea.md` rewritten whole, findings first

## Decisions

Each [!DRAFT] agent-authored 2026-12-08, vetoable.

1. Python is 3.14, as `python/pyproject.toml` says, not 3.13.
2. The host is the core's world side (REFERENCE), not a strict layer: it
   performs what a run asks, by performers handed in.
3. The listing is the policy's whole ask, row 7 included (`Monitor` world-side,
   its sink handed in), though that row's worth is left to the owner.
4. A group is written `path[tests]`, `path[support]`; a world-side line names
   standard-library modules bare, as MAY_NAME lets it. Neither is the
   policy's; both are listed as gaps.
5. "Re-exported names" split in two: the edge modules (row 1) and
   `tea/tea.py` (row 5). A facade re-exporting its own layer's names is
   within one layer (WITHIN), so no difference.
6. A module's role (test, support, facade, edge, shipped) is read off its
   file name (`measure.py`, `role`).

## Open Questions

None beyond the page's "What the policy didn't answer".

## Final report

Checks: `layering/python-tea.d/check.sh` runs clean against `python/` at
`4399688`; `measure.py` passes ruff, ruff format and basedpyright (0
errors); `check.sh` passes shellcheck. Nothing under `python/` changed.

Results: [the page](../python-tea.md), findings first: the layering asked
for, ten differences with cost and judgement, the `isinstance` difference
priced with two sketches, benefits today and per row, the gaps, and four
ordered changes for the Python's session (the fourth only on the owner's
ruling). Measurements: [`check.sh`](../python-tea.d/check.sh) over
[`measure.py`](../python-tea.d/measure.py).

Deviations: none from the scope. Row 7's "traces unchanged" and every cost
are predicted, not run, as the page says.

What I would now remove or simplify: `measure.py`'s `lines` section, which
only feeds cost estimates; and its `reexports` output, whose `layer:module`
keys are terse enough that the page restates them.
