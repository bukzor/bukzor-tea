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
  - docs/dev/mealy-kernel/docs/ # tea-par.md, tea-run.md, tea-thinning.md, tea-places.md; read only
  - measure/README.md # read only; run the scorer, do not edit it
  - python/.claude/rationalize.kb/2026-12-07-041-eighth-review.md # the form and the bar
---

# A thirteenth review: is it done?

**Parent:** [the plan](../rationalize.md) (fifty-fourth)

## Problem Statement

Four reviews in a row each found one thing an author could write that the
checker passed and the code could not take. One agent then swept that whole
class over every parameter an author touches (unit 053) and mended what it
found. Read the whole cold and say whether the plan's "done when" is met,
by the owner's two sentences of 2026-12-07: "formalism is rigorous and
simple, implementation is useful and usable." Change nothing but this file.
Do not open the earlier handoff files other than the one named above until
your findings are written.

The bar: a finding is worth a unit if a reader would be misled, a statement
is false, a behaviour is a fault, or a piece does nothing useful. A
preference is not a finding. Do not manufacture findings, and do not
withhold one.

That class has been swept, so spend little there (one spot-check of your
own choosing, to say whether the sweep can be trusted) and look where the
recent reviews did not:

- **Simple.** Today the library grew a run, a `Changes`, a `Par`, two
  performers, an `Event` type and some ten assertions. Read `tea/` as one
  thing: is each piece still the plainest true statement of what it does,
  now that the others exist? Name anything two pieces say twice, anything
  one piece exists only to serve another's typing, and any assertion whose
  message an author could not act on. Run the scorer and compare against
  `34c6fe3` (this morning): for the growth, say what the reader got.
- **Usable.** Write, in `trash/054/`, the program a newcomer would write
  first after reading only `python/README.md` and `ask.py`: a counter that
  fetches a number when asked (a cause with a result), run on a host of
  their own with two modules. Record every place you had to open another
  file to proceed, every error you met and whether its message sent you to
  the fix, and how many lines were ceremony. Then two of them side by side.
- **Rigorous.** Each law in "What the formalization is owed" against the
  kernel's four notes, word for word; and each sentence the spec says
  "nothing checks" of: is it stated where the author who must keep it will
  read it?
- The standing parts: the reading test where a line fails it; each
  acceptance criterion against the code.

Report: findings worth a unit, most serious first with file and line; then
what the coordinator can fix by hand; then the verdict in one sentence. At
most 90 lines.

**Scope (only these files):** this file; `trash/054/**` (untracked).

## Steps

- [x] Read cold; checks: pyright 0, ruff, format, 78 passed. Scorer:
      `trash/054/score-*.out`. Probes: `trash/054/*.py`, each `*.out` beside,
      checked by `pyrightconfig.json` there. Then 053's table, after findings.

## Decisions

- As 041: worth a unit only if a fix changes behaviour and wants a test.
- The newcomer's slips were made writing from the two files, not invented.

## Open Questions

- Finding 1's remedy (a type, or the claim narrowed): the coordinator's.

## Final report

**Worth a unit (one, small):**

1. `host.py:161`, `spec/README.md:175-179,356-361`, criterion 4 are false:
   `Host(Counter(), Performer(Fetched, lambda _f, _g: None), world)` checks,
   as pyright solves the inline call against `Performs[Fetch]` to
   `Performer[Fetch | ... | Fetched]` (`type[Fetched]` fits any wider `C`).
   So with a module taking `object`, as `traces.notes`. `Fetch` is silently
   unperformed; the counter shows `[0]` (`widened.py`). Named first, or in a
   sum, it is refused (`m1.py`, `widened_asker.py`). The typing's, not
   pyright's.
2. With it: a subscription that gives a list makes `Run.step`, stated total,
   raise `TypeError` (`run.py:39`, `spot_message.py`), a defect by
   `spec/README.md:301`. 053 had it (row 10), left as "stated"; I read that
   after.

**Spot-check:** 053 holds on sources (`spot.py`). It missed 1, trying each
constructor alone: trust it on what a parameter admits, not on inference.

**Usable:** `counter.py`, 56 lines, 14 ceremony (imports, 4 `@override`, a
no-op `hold`, `Performer[Show[View]]`). Opened `tea/host.py` for
`Performer(cause, perform)` and the generic `Show`. Met: a non-frozen result
(pyright's `__hash__` message, near enough); `Performer(Show, show)`
"partially unknown", which does not send to the fix; a result not held,
silent `[0]`. Two side by side (`pair.py`): right first time, no change.

**By hand:**

- `python/README.md`: a host of `Performer`s, the world's `Hold` included,
  in three lines; and that a result reaches a program only if it holds it.
- `pump.py:62`, `host.py:215`: say why, as `loop.py`'s message does.
- `Host.give`: one thread (`spec/README.md:244`), where a host's author reads.
- `Machine`'s docstring (`machine.py:140-143`): state a hand-written parent's
  two duties (`spec/README.md:199-202`) as duties nothing checks.
- `is_value` and `loop.py:29` answer "a value?" twice: fold the `__eq__`
  clause in.
- Owed 4: like 5, it needs that nothing (a subscription's machine included)
  tells apart what `==` holds equal.
- The scorer counts `host_refused.py`, a fixture, as design (+10).

**Simple, rigorous:** +97 since `34c6fe3`: `Par` +37, run cut +13, refusals
+17, performers +21, fixture +10, each for a criterion or a named test. Owed
1-6 match the kernel's four notes.

**Verdict:** not done, by one small unit (1, with 2); the rest by hand.
