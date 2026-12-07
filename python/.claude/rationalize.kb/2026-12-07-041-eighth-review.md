---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria, the owner's rulings (2026-12-07 especially), "For the owner", "Done when"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - python/.claude/rationalize.kb/2026-12-07-037-seventh-review.md # the form and the bar
  - python/.claude/rationalize.kb/2026-12-07-038-a-pump-that-failed-says-so.md # after your own reading
  - python/.claude/rationalize.kb/2026-12-07-039-what-the-types-can-carry.md # after your own reading
---

# An eighth review: is it done?

**Parent:** [the plan](../rationalize.md) (forty-first)

## Problem Statement

The seventh review found one fault; unit 038 fixed it (a pump that failed
says so) and unit 039 followed from the owner's ruling on assertions (what
the types can carry, they carry), and changed how a host is given its
modules: performers are added, `p + q`, and a host takes one performer. The
coordinator then put back, by hand, a run-time error for a cause no module
performs (`0fb0667`). Nobody has read any of that cold. Read the whole and
say whether the plan's "done when" is met. Change nothing but this file.

The bar is the seventh review's: a finding is worth a unit if a reader would
be misled, a statement is false, a behaviour is a fault, or a piece does
nothing useful. A preference is not a finding. Do not manufacture findings,
and do not withhold one.

Cover the usual (the reading test; the spec against the Python, statement by
statement; each acceptance criterion; the README against a newcomer), and
these:

- `tea/host.py` as a host's author reads it: `Performer` is now both one
  module and a sum of modules; `_performer` builds a sum past the
  constructor; `NOBODY`; `SyncPerformer` beside them. Is this the simplest
  true statement of "modules, added"? If a plainer one exists that keeps the
  checker's refusal, probe it in `trash/041/` far enough to say what it
  costs.
- The checker's gap (a host without a performer of `Hold` or `Show` passes
  where pyright infers the host's types). Reduce it to a clean, minimal file
  in `trash/041/` that has no other errors, and say whether it is a fault of
  pyright or of how the host is typed. If of the typing, say what typing
  closes it.
- The failure rule: the owner's three kinds (an assertion of a bound the
  types cannot carry; one they could; any other exception) against every
  `assert` and `raise` outside the tests, and the spec's wording.
- The refusal test, which runs pyright on a copied file: is it sound, and
  what does it cost the suite?
- Whether anything the two units added does nothing useful.

Report: findings worth a unit, if any, most serious first with file and
line; then what is small enough for the coordinator to fix by hand; then the
verdict in one sentence. At most 80 lines.

**Scope (only these files):** this file; `trash/041/**` (untracked).

## Steps

- [x] Read cold, then 037-039. Checks: pyright 0, ruff, format, 47 passed.
- [x] Probes, `trash/041/` (`.out` beside; run from `python/`); report.

## Decisions

- As 037: worth a unit only if a fix changes behaviour and wants a test.

## Open Questions

- Owner's call: the refusal as an expected error (`expect.py`, a
  `# pyright: ignore[...]` per line, which the config fails once unneeded):
  no test time, subprocess, copy or `exclude`, but the rule forbids it.
- Owner's call: close the gap by typing (`remedies.py`): `Host(program)`,
  then its performer, refuses a missing `Show`, at the price of a half-made
  host. Or report it upstream (outward; two searches found no issue).

## Final report

**Worth a unit:** none. **Small, by hand:**

1. `tea/host_test.py:156-163` uses `cast` (forbidden) to build a performer
   that cannot exist. The real case needs none: `Host(CausesAtTheStart(()),
   DOUBLER + Performer(Hold, holds))` type-checks and raises naming
   `Show(view=())` (`canary.py`). That pins why the check exists, and fails
   the checks once pyright is fixed.
2. `pyproject.toml:9-12`: pyright is not a dev dependency. The checks and the
   refusal test use basedpyright 1.40.2 from a venv outside this repository
   (`PATH`). On a fresh clone the test errors. Add `basedpyright` to `dev`.
3. `spec/README.md:177-179` puts `host.py:76`'s assertion (a performer's) among
   failures "the model has". It is kind 2, a typing defect (pyright's), as
   `:208-210` says.

**The gap is pyright's** (`gap.py`, no other error). pyright 1.1.414 and
basedpyright 1.40.2 accept the call and refuse the same value returned.
mypy 2.4.1 refuses both, and no `C` satisfies both parameters. It happens
only when `Hold` or `Show` is missing and another member is shared
(`gap-variants.py`). A missing program cause is always refused, even one of
three (`asker-gap.py`).

**`host.py`:** no plainer statement keeps the refusal. `+` needs one point
where the type is vouched for, not checked. `_performer` is that point, a
cast in all but name, and it says so. A subclass with its own constructor
needs a forbidden ignore and makes the vouching public (`plainer.py`). Each
`SyncPerformer` is of `Read`, so its `performing` never runs, and
`World.performer`'s type claims a `Read` no host performs. Leave it, as 037.

**Failure rule:** `host.py:76` is kind 2, and `pump.py:87,97` are the rule
itself. `trace.py:31,33` and `wire.py:65,81,84` are kind 1, and so are the
bounds behind the `ValueError`s at `wire.py:44,80`. Neither function is
stated total, so no rule is broken.

**Refusal test:** sound. It counts the errors exactly, and each names
`Double`. The copy is needed: pyright skips the excluded file even when
named. It is 1.36 s of the suite's 1.91 s. Nothing 038 or 039 added does
nothing useful.

**Verdict:** done. No finding is worth a unit, the checks pass, and three
small things need fixing by hand.
