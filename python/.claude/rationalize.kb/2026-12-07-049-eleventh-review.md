---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria; the owner's rulings, 2026-12-07 especially; "Done when"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - docs/dev/mealy-kernel/docs/ # tea-par.md, tea-run.md, tea-thinning.md; read only
  - measure/README.md # read only; run the scorer, do not edit it
  - python/.claude/rationalize.kb/2026-12-07-041-eighth-review.md # the form and the bar
---

# An eleventh review: is it done?

**Parent:** [the plan](../rationalize.md) (forty-ninth)

## Problem Statement

The tenth review found three faults at the boundary, and the kernel session
five sentences; unit 048 mended them. Read the whole cold and say whether
the plan's "done when" is met, by the owner's two sentences of 2026-12-07:
"formalism is rigorous and simple, implementation is useful and usable."
Change nothing but this file. Do not open the earlier handoff files other
than the one named above until your findings are written.

The bar: a finding is worth a unit if a reader would be misled, a statement
is false, a behaviour is a fault, or a piece does nothing useful. A
preference is not a finding. Do not manufacture findings, and do not
withhold one. Each of the last three reviews found something by attacking
a boundary nobody had tried; so attack, in `trash/049/`:

- Every sentence in the spec that says "every", "each", "any", "never",
  "only" or "nothing": try one case it did not have in mind (an empty
  thing, the same thing twice, a thing inside a place, a thing that
  raises, a thing given during a drain).
- Every `assert` and `raise` outside the tests, against the owner's three
  kinds: reach each one from outside, and say whether its message would
  tell an author what they did.
- A program or a host an author might plausibly write that type-checks and
  then misbehaves silently.

And the standing parts: the reading test where a line fails it; each
acceptance criterion against the code; the README against a newcomer who
reads only it and `ask.py`; each law in "What the formalization is owed"
against the kernel's three notes, word for word.

Run the scorer on `python/tea` and name the three heaviest parts; for each,
say whether a reader would agree it is the hardest thing to hold in mind,
and whether anything plainer is true.

Report: findings worth a unit, most serious first with file and line; then
what the coordinator can fix by hand; then the verdict in one sentence. At
most 80 lines.

**Scope (only these files):** this file; `trash/049/**` (untracked).

## Steps

- [x] Read cold: CLAUDE.md, the plan, README, every `.py`, `spec/`, the
      kernel's three notes, `measure/README.md`; 041 only, of the handoffs.
- [x] Checks: pyright 0, ruff, format, 68 passed. The scorer on `tea/`.
- [x] Probes in `trash/049/` (`.out` beside each; run from `python/` with
      `PYTHONPATH=.`): quantifiers, each `assert`/`raise`, silent hosts.
- [x] Laws against the kernel's notes; README against a newcomer; criteria.
- [x] Final report.

## Decisions

- As 041: worth a unit only if the fix changes behaviour and wants a test.

## Open Questions

- Not a finding: a held source no module runs is silent (a world with no
  `SyncPerformer(Read, ...)` of `Time` gives every `Sampled(Time, ...)`
  nothing, and type-checks). Closing it needs each source module to name
  its class: more mechanism, for the owner's "usable".

## Final report

**Worth a unit (one small unit, both):**

1. `host.py:18,189`, `pump.py:52`, `testing.py:52`: events are typed
   `object`, so the likeliest non-value (an event class without
   `frozen=True`) passes the checker and dies at `pump.py:58`. Typed
   `Hashable` there, pyright refuses it and a list, passes a frozen
   dataclass holding a list (the depth the assert keeps), and the package
   stays at 0 errors, 67 tests passing (the refusal test counts the probe's
   added line) (`typed/`, `typed.out`, `hashable.py`). By the owner's ruling, a poor-typing defect; and
   `spec/README.md:14-15` ("The types cannot say so") is false in part.
   Wants one line in `host_refused.py`.
2. `host.py:189-198`: a give to a failed pump still asks the world's readers
   and appends every event, then raises `Failed`: three gives after a
   failure made 3 reads and queued 6 events (`runtime.out`). The docstring's
   "all of them, or none" and the spec's "does nothing else" (`:261`) are
   false of it. Check the failure before reading; a test.

**By hand:**

3. `spec/README.md:129` "an event in no place, as the world's are": the world
   may give a placed event (vetoable 17); `First(Tick(1))` reaches only the
   first part (`runtime.out`).
4. `:533-534`, owed 5: `InPlace`'s route omits "an event in its place as the
   value placed", the case `tea-run.md` corrected `tea-par.md` for omitting.
5. `:16-17` "A program is given events ... meets nothing else", and
   `machine.py:97-98` "the events it holds": it is given messages (the
   canvas, `Sample`s). `:41-42` "one for every event": every event but a
   reading.
6. `README.md`: nothing says how to run a program. A newcomer with it and
   `ask.py` must find `testing.run` and `ASKER_PERFORMER` alone; one line.

**Asserts and raises:** `pump.py:58` kind 1 at depth, kind 2 at the surface
(1); names the event. `host.py:205` kind 1; names the readings. `trace.py:31,33`,
`wire.py:65,81,84` kind 1 on a record or trace; each names only the value
(`AssertionError(1.5)` for a float, `wire_float.out`), which with the
spec's list suffices. `wire.py:44,80` name the class. `pump.py:72` is the rule.
041's checker gap is closed: every host missing `Hold` or `Show`, inferred or
not, is refused (`gap.py`). Other quantifiers held (empty give, script and
holds; `Par(a, a)`; a subscription or performer twice; gives during a
drain; a performer of a place class performs nothing, not plausible).

**Laws:** 1, 4, 5, 6 match the kernel's notes in substance, the thinning's
"`X` at any depth" carried by the spec's definition of an event of a source;
4 and 5 cite scratch checks outside the build, as the notes say. Criteria 1-5
hold in the code; nothing found that no criterion needs.

**Scorer:** `Pump.__init__` 28, `Host.__init__` 19, `trace.replay` 18. The
first two score attribute writes and annotated names, not cases; a reader
holds neither as hard. `replay` is fair. What is hard is `Run.step` (9: the
drop rule, `held` rebound per call) and `Performer`'s placing recursion with
`_performer` (10, 4); nothing plainer found. `host_refused.refused` is scored
as a part: `design-scorer`'s note, not this plan's.

**Verdict:** not done, by one small unit (1 and 2); the rest is wording.
