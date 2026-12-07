---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, 2026-12-07: the three kinds of failure
  - python/.claude/rationalize.kb/2026-12-07-054-thirteenth-review.md # its Final report, all of it
  - trash/054/ # widened.py, m1.py, widened_asker.py, spot_message.py, counter.py, pair.py, each with its output
  - python/.claude/rationalize.kb/2026-12-07-053-what-the-types-admit-swept.md # the sweep: its table and its method
  - python/tea/ # host.py, run.py, loop.py, machine.py, pump.py
  - python/traces.py
  - spec/README.md
  - python/README.md
---

# A cause nobody performs is an error, whatever the checker says

**Parent:** [the plan](../rationalize.md) (fifty-fifth)

## Problem Statement

The thirteenth review (054) wrote a newcomer's first program and found the
library's central promise false of it: a host whose performer is written
inline, `Host(Counter(), Performer(Fetched, f), world)`, passes the checker
though nothing performs `Fetch`, and at run time the cause is silently
unperformed. The checker solves the inline call against what the host
expects and widens the performer's type. Named first, or in a sum, it is
refused.

This is the third time "the checker refuses a host that leaves a cause
unperformed" has been found false (041's gap; 047's note; now this), and
each time the run-time refusal had been deleted on the checker's word.

**1. The run refuses it, always.** The coordinator's ruling, [!DRAFT]
2026-12-07, vetoable by the owner: a cause no module performs is an error
that names the cause, at the moment it is caused, and that assertion stays
whatever the checker can be made to say. By the owner's three kinds it is a
bound the types carry only in part, so the type carries its part and the
assertion the rest (as `Event` and `is_value` do). Restore it (unit 039's
commit `0fb0667` is the form: each module says whether it performed), for
the program's performer and the world's alike, with a message that tells
the author what to write. A test from the review's `widened.py`.

**2. The type refuses more.** Probe in `trash/055/` how to stop the inline
widening (the review says it is the typing's, not pyright's): what a
`Performer`'s constructor must look like so that its type comes from its
own arguments and not from where it is used. Take it if an author writes
nothing more for it. Then sweep the same thing the review says 053 missed,
inference at a use: for each thing an author constructs inline as an
argument (a performer, a sum of them, a subscription in a returned list, a
`Par`, a `Monitor`), does the expected type widen it past what the code
takes? A row per case in your report, as 053's table.

**3. A subscription that gives what is not a value** makes `Run.step`,
stated total, raise `TypeError`. 053 left it as stated. By the three kinds
it is refused where the message enters, by an assertion that names the
subscription, unless a type can say it.

**4. The newcomer's silent `[0]`.** A result the program does not hold is
dropped by design ("held is one rule"), and the review met it as a silent
failure. Do not change the rule. Say it where a newcomer reads (the README,
and `Machine.subscriptions`' docstring), and say in your report whether a
cheap aid exists that is not a change of meaning (a monitor's record of an
event no subscription took, say), without building it.

**5. By hand, the review's list**, each item: the README's host in three
lines; the two assertion messages that do not say why; one thread, at
`Host.give`; a hand-written parent's two duties in `Machine`'s docstring;
`is_value` and `loop.py`'s check folded into one; owed 4's missing
condition. (The scorer's counting of `host_refused.py` is not yours:
`measure/` is another session's.)

The traces under `spec/` should not change. Score `python/tea` before and
after. Commits that each pass the checks: 1, 2 and 3 each alone, then the
sentences. The record last. Do not push. In the Final report: the spec's
sentence on what refuses an unperformed cause, old beside new.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/055/**` (untracked).

## Steps

- [x] Read; checks (78); score before, `trash/055/score-before.out` (349).
- [x] 1. The run refuses an unperformed cause.
- [x] 2. Probe the widening (`trash/055/forms.py`, `real.py`), mend it, sweep
      inference at a use (`sweep.py`, before and after).
- [x] 3. A subscription that gives what is no value.
- [x] 4, 5. The sentences.
- [x] Score after, `trash/055/score-compare.out` (349 to 360); the record.

## Decisions

- 1: the assertion is `Performer.perform`'s (each module says whether it
  performed), so it holds of the program's performer and the world's; a
  `Performs` written by hand is unchecked, as the spec already says.
- 2: `__init__[Exact](self: Performer[Exact], cause: type[Exact], ...)`
  (`forms.py`: of five forms, only a self-typed generic `__init__` stops the
  widening; `__new__` and a factory widen too). `SyncPerformer` needs the same,
  and then cannot call `super()` (typed by the class's own parameter): it calls
  `Performer.__init__` through a `type[Performer[Exact]]` variable.
- 1's test began as `widened.py`'s form; once 2 made that a type error it moved
  to `host_refused.py`, and the run-time test took the form no type refuses:
  a subclass named as its base, `Performer[Double](DoubleTwice, doubles)`.
- 3: an assertion in `Run.step`, no type: a `Hashable` bound on messages would
  bound ~20 generic declarations and every part's messages, and still pass a
  frozen dataclass holding a list.
- 5: folding `__eq__` into `is_value` also refuses an event or message compared
  by identity; the checker already refuses such events (`Event`).

## Open Questions

- Owed by the coordinator: criterion 4 in `../rationalize.md` ("the checker
  refuses a host that leaves a cause unperformed") wants "and the run".

## Final report

Checks: pyright 0, ruff, format, 80 passed. Traces and the wire unchanged.
Score 349 to 360: +3 `_unplaced` (the message names the class to add), +2 the
two `Exact`s, +1 each assertion, +4 `host_refused` (not mine to judge).

Spec sentence, old: "A cause no module performs is not looked for when it is
caused." New: "Whatever the checker passes, a cause no module of a `Performer`
performs, the program's or the world's, is an error that names the cause, as
it is caused [...]: a bound the types carry only in part, as a `type[...]`
admits a class below the one it names." And the checker's sentence gains "its
type is taken from its own arguments, not from where it is made".

Sweep, inference at a use (`sweep.py`; before is commit 1's tree):

| # | Made inline | Before | After |
|---|---|---|---|
| 1 | program's `Performer(Fetched, lambda)` | passes, silent | refused |
| 2 | world's `Performer(Hold, lambda)` | passes, silent | refused |
| 3 | `SyncPerformer` of the wrong class, either side | passes, silent | refused |
| 4 | `Performer(...)` as `run`'s performer | passes, silent | refused |
| 5 | a sum of inline performers | refused | refused |
| 6 | `Each`/`Sampled` of a wrong class in a returned list | refused | refused |
| 7 | `Par`, `Monitor` as the program | refused | refused |
| 8 | `Each(Fetched)` where `Each[Message]` expected | passes, sound | passes |
| 9 | `Performer[Fetch](Special, f)`, a subclass | passes | passes; run refuses |

"Silent" in the before column is before commit 1; at commit 1 each is a
run-time error. Row 9 is why the assertion stays.

The silent `[0]`: a cheap aid that changes no meaning exists: a world module of
`Hold` that records the sources held could flag an event given of none of them
(a debugging module, opt-in). Not built.
