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

# A twelfth review: is it done?

**Parent:** [the plan](../rationalize.md) (fifty-first)

## Problem Statement

The eleventh review found one small unit (events typed `object`; a failed
pump's host still reading and queuing), and unit 050 did it. Read the whole cold and say whether
the plan's "done when" is met, by the owner's two sentences of 2026-12-07:
"formalism is rigorous and simple, implementation is useful and usable."
Change nothing but this file. Do not open the earlier handoff files other
than the one named above until your findings are written.

The bar: a finding is worth a unit if a reader would be misled, a statement
is false, a behaviour is a fault, or a piece does nothing useful. A
preference is not a finding. Do not manufacture findings, and do not
withhold one. Each of the last four reviews found something by attacking
a boundary nobody had tried; so attack, in `trash/051/`:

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

**Scope (only these files):** this file; `trash/051/**` (untracked).

## Steps

- [x] Read cold (of earlier handoffs, 041 only); checks; scorer.
- [x] Attacks in `trash/051/` (`.out` beside each, run from `python/`;
      "probe N" is `probes.py`); report.

## Decisions

- As 041: worth a unit only if the fix changes behaviour and wants a test.
- The remedy is an assertion: no Python type says "a class, but not a place
  class, and not a subscripted generic".

## Open Questions

None.

## Final report

Checks: pyright 0, ruff, format, 69 passed.

**Worth a unit, one:** a class the run tests by `isinstance` (a source,
`at`, a performer's class) is typed `type[...]`, which the checker lets be
a place class or a subscripted generic (`machine.py:22` says a source is
never a place class; nothing holds anyone to it).

- `Performer[First[object]](tea.First, f) + Performer[Second[object]](...)`
  for `Par(Asker(), Asker())`: pyright 0 errors; it performs nothing,
  silently (`place_performer.py`), as `host.py:63-71` strips the place
  first. Spec `:160-163` and criterion 4 ("the checker refuses a host that
  leaves a cause unperformed") are false of it.
- `tea.Each(Result[int])`, a generic event class: pyright 0 errors, then
  `TypeError` ("Subscripted generics cannot be used with class and instance
  checks") from `Each.step` (`machine.py:80`), a total function, at the
  host's first event: the owner's third kind (`generic_class.py`).
- Remedy: one predicate beside `Source`, asserted where a class is named
  (`Each`, `Sampled`, `Performer`), naming it; `machine_test.py:15` becomes
  a refusal.

**By hand:**

1. `changes.py:17-19`, spec `:325`: a source looks for its own class among
   those held, so `Each(Tick)` or `Sampled(.., at=object)` never starts a
   source of `Tock` (probe 2). Say "its class or one above it"; `Bell`
   (`pump_test.py:257`) likewise.
2. Two monitors of one name write one stream: `Par(CANVAS, CANVAS)` gives
   76 "clock" records, 20 divergences (probe 4). Spec `:376-394` should say
   a name is one monitor's within a run.
3. Owed 2's "every function and arguments" holds only of a sink that
   returns; a raising one fails the run as the program's error (probe 5).
4. `wire.py:44` names no module: "two dataclasses are named View: View" for
   `vocabulary(ask, canvas, tea, par)` (`messages.out`).
5. `README.md` never says how events reach a host (`host.give`).

**Clean:** every other assert and raise, each reached, its message (with
its line) telling the author what they did; the spec's universals at empty
gives, twice-held subscriptions, gives in a drain, failures in and out of
one. Owed 1-6 match the kernel's three notes, corrections included.

**Scorer:** `Pump.__init__` 28, `Host.__init__` 19, `trace.replay` 18. A
reader agrees only on `replay` (four arms sharing `result`; nothing
plainer). The constructors weigh fields and names: the plainer truth is
"the pump is eight fields". Its weight is `drain` with `draining`,
`failure` and `unperformed`; the hardest pure part, `Run.step` (9).

**Verdict:** not done, by one small unit (a class the run tests by
`isinstance` is asserted to be one it can test), then five sentences.
