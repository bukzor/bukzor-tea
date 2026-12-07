---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria, the owner's rulings, "For the owner", "Done when"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - python/.claude/rationalize.kb/2026-12-06-035-sixth-review.md # the form; its folds, all rated "leave": do not reopen one without new evidence
  - python/.claude/rationalize.kb/2026-12-07-036-the-host-owns-the-turn-and-its-modules.md # its Open Questions, after your own reading
---

# A seventh review: is it done?

**Parent:** [the plan](../rationalize.md) (thirty-seventh)

## Problem Statement

The sixth review found five faults at one boundary and nothing else worth a
unit; unit 036 fixed them. The plan is done when a review by the owner's
standard finds nothing worth a unit. Read the whole cold and say whether it
is. Change nothing but this file.

Hold the bar where the owner set it, neither lower nor higher: a finding is
worth a unit if a reader would be misled, a statement is false, a behaviour
is a fault, or a piece does nothing useful. A preference is not a finding.
Do not manufacture findings to have a report, and do not withhold one to
have a verdict.

Cover:

- The reading test, line by line where a line fails it.
- The spec against the Python, statement by statement, and "What the
  formalization is owed" against what is tested.
- Each acceptance criterion against the code.
- Unit 036's changes especially, since nobody has read them cold: `give`
  drains and a drain inside a drain does nothing; every performer of a cause
  performs it; the first `Hold` and `Show` at the first drain; the thinning's
  new wording and its test.
- 036's open points: every host needs a `Hold` and a `Show` performer even to
  ignore them (after "a host with no dense source needs no `Read`", is that
  consistent?); its remark that `SyncPerformer` could go.
- The plan's "For the owner" list: is each item still true of the code, and
  is anything missing that the owner would want to veto?
- The README: would a newcomer who reads only it and `ask.py` be told
  anything false?

Probes go in the repository's `trash/037/`. Report: findings worth a unit,
if any, most serious first with file and line; then what is small enough for
the coordinator to fix by hand, as a list; then the verdict in one sentence:
done, or not, and why. At most 80 lines in all.

**Scope (only these files):** this file; `trash/037/**` (untracked).

## Steps

- [x] Read cold: `CLAUDE.md`, the plan, `README.md`, every `.py`, all of
      `spec/`, then 035 and 036.
- [x] Checks at the start: pyright 0, ruff, format, 43 passed.
- [x] Probes in `trash/037/`: `boundary.py` (`.out` beside; run from
      `python/` with `PYTHONPATH=.`), `coverage.out`.
- [x] The report; verdict; commit.

## Decisions

- A finding meets the brief's bar; it is "worth a unit" only if fixing it
  changes behaviour and wants a test. A false sentence is a hand fix.

## Open Questions

- Finding 1's fix is a choice: a pump whose drain raised refuses every
  later drain, loudly (house style: fail hard), or resets its guard and
  goes on (the error surfaces once; state may be half-stepped). I'd take
  the first.

## Final report

**Worth a unit.**

1. **A drain that raises silences the host for good** (`tea/pump.py:75-81`).
   `draining` stays `True`, so every later `give` appends and returns:
   no error, nothing taken (`boundary.out` B: two ticks queued, untaken).
   036 chose "the error surfaces, and the pump is done", but only the first
   error surfaces; the rest is silence, against fail-hard, and in any arena
   whose loop logs a callback's exception and goes on (a browser's) the
   program just stops. `drain`'s docstring ("the drain under way takes what
   was appended") is then false: none is under way. A few lines and a test.

**Small, by hand** (each a false or stale statement):

- `spec/README.md:161-164` lists `Read` among causes "performed by each
  performer of a class it is of". It never passes `Host.perform`: only sync
  performers are asked, by `gives`, so a plain `Performer(Read, f)` or
  `Performer(object, f)` is never handed one (`boundary.out` A). Line 174
  says so; 161-164 should list `Read` apart, as asked, not performed.
  Criterion 4's "Every performer of a cause performs it" needs the same
  exception.
- `python/README.md:9`, "Inside `tea/`": the list includes `canvas.py`,
  `ask.py`, `traces.py`, which are not. A newcomer is told a false path.
- `spec/README.md:180`, "A test's host has ... the doubler": only `given`'s
  does; `run` adds it only if handed it.
- "For the owner" 6 is stale: `match` went in 033; `sampling.py` holds
  `Sample`, `Sampled`, `Latest`, of a piece. Item 2's "the host" is the
  pump, and "swaps two of the spec's pump rules" is moot since 025.
- Missing from "For the owner": broadcast dispatch, 036's [!DRAFT]
  coordinator ruling, vetoable, which replaced the first-in-MRO rule; and
  finding 1's choice.
- `Host.perform`'s `give` parameter (`tea/host.py:97`): the host always
  passes its own; only `host_test.py` passes another. Drop it, and test
  dispatch through `run`.
- Untested: the canvas's help (`canvas.py:123-127`, its open view),
  "resume" while running (`:82`) and an unbound key (`:176`) are in no
  test or trace (`coverage.out`); the spec's tables for them are checked
  by reading only. `ask.py:40`, `Log`, has no docstring beside `Hello`'s.

**The brief's questions.** 036's changes read true cold: `give` drains,
a nested drain returns, the first `Hold`/`Show` come at the first drain
(a source that gives as it starts is taken: host tests), broadcast is
tested with two dense modules, rule 3 has its reason and a pinning test,
and the thinning test proves a slightly stronger claim than the spec's
(it exempts events of `X` that are readings of `D`), so the spec's holds.
"Owed to the formalization": 1 and 3 tested as stated; 2 untested, and
says so. Criteria 1-5 hold of the code, but for 4's `Read` wording.
**Hold/Show needed even to ignore, `Read` not**: consistent once `Read` is
called what the code makes it, a question asked of sync performers (none
means no dense source), not a cause dispatched: a cause nobody performs is
a lost effect; a question nobody answers is an empty world. Fix the words
(above), not the code. **`SyncPerformer` could go?** Leave. Its
`performing` never runs (`host.py:63-65`, 0 hits), but with readings given
by an appending `give`, a performer that kept that `give` and called it
later would put readings out of place, silently; the returning signature
is what makes "just before" true.

**Verdict:** not done, by one small unit: a drain that raises must fail
loudly, not silence the host; the rest is wording the coordinator can fix
by hand.
