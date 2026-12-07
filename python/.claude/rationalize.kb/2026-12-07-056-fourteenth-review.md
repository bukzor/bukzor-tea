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
  - python/.claude/rationalize.kb/2026-12-07-041-eighth-review.md # the form and the bar
---

# A fourteenth review: is it done?

**Parent:** [the plan](../rationalize.md) (fifty-sixth)

## Problem Statement

The thirteenth review wrote a newcomer's first program and found a host
that passed the checker with a cause unperformed; unit 055 mended it. Read
the whole cold and say whether the plan's "done when" is met, by the
owner's two sentences of 2026-12-07: "formalism is rigorous and simple,
implementation is useful and usable." Change nothing but this file. Do not
open the earlier handoff files other than the one named above until your
findings are written.

The bar: a finding is worth a unit if a reader would be misled, a statement
is false, a behaviour is a fault, or a piece does nothing useful. A
preference is not a finding. Do not manufacture findings, and do not
withhold one. "Done" is an acceptable verdict and so is "not done"; say
which is true.

Do the work a user would, in `trash/056/`, before you read `tea/`'s
internals, with only `python/README.md`, `ask.py` and `canvas.py` open:

- A program of your own that is not a counter and not an asker: a
  stopwatch with laps, say, that reads the time when a key goes down and
  when a lap is asked for, saves each lap by a cause whose result it hears
  of, and shows its laps. A host for it of your own modules, one of them a
  dense source. Run it on a script of events. Record every file you had to
  open beyond those three, every error and whether its message sent you to
  the fix, and anything that was silently wrong.
- Then that program beside a second instance, and beside a different
  program, by `Par`. Then monitor it, write its trace, read it back and
  replay it.
- Then try to misuse it the way a hurried author would, five ways of your
  own choosing, and record for each whether the checker, an assertion with
  a usable message, or nothing caught it.

Only then read `tea/` and the spec, and do the standing parts: the reading
test where a line fails it; the spec against the Python, statement by
statement; each acceptance criterion against the code; each law in "What
the formalization is owed" against the kernel's notes.

Report: findings worth a unit, most serious first with file and line; then
what the coordinator can fix by hand; then the verdict in one sentence. At
most 90 lines.

**Scope (only these files):** this file; `trash/056/**` (untracked).

## Steps

- [x] A stopwatch with laps and a host of my own modules
      (`trash/056/stopwatch.py`, `host_stopwatch.py`), from the three files
- [x] Beside itself and the asker by `Par` (`par_stopwatch.py`); monitored,
      traced, read back, replayed (`trace_stopwatch.py`)
- [x] Five misuses (`misuse.py`, checker's verdict in `misuse.pyright`)
- [x] `tea/` and `spec/` read; reading test, spec against Python, criteria,
      laws against `tea-run.md`, `tea-thinning.md`, `tea-places.md`
- [x] Findings, verdict. Checks: pyright 0, ruff, format, 80 passed.

## Decisions

- Read `rationalize.md` and 041 only after the user's work: the plan
  describes internals a newcomer would not have.
- Probes run from `trash/056/` (`./check.sh`; `PYTHONPATH=../../python`).

## Open Questions

None.

## Final report

**The user's work.** Opened beyond the three: `tea/tea.py`, `tea/host.py`
(`Host`, `Performer`, `SyncPerformer`, `Read`, `Give`; `Event` lives in
`tea/machine.py`), and for tracing `tea/monitor.py`, `tea/trace.py`,
`tea/wire.py` (`vocabulary`). `Hold`/`Show` from `tea.changes` I guessed from
the README. The stopwatch ran right first time: laps 1000, 1500, 400 (taken
stopped), 500, results heard later through a deferred store. Every checker
error was mine and its message led to the fix (an invariant `Show[View]`,
an `object` script). One run-time error, "a trace holds Sampled, which is not
a known class", left me to guess the module (`vocabulary(stopwatch, tea)`
works; a monitored `Par` also needs `tea.par`). `Par` of two watches and of
watch-and-asker: right; `Started` reached the asker in its place; an event in
no place reached both watches and showed twice, one per call (spec:156 and
rule 3 say so). Traced inside the `Par`, read back, replayed: no divergence;
a watch whose laps are 1 ms longer gave exactly its two `Updated`s.

**Misuses.** (1) Performer of the result, not the cause: checker refused;
at run time "no module performs SaveLap(...): add one of its class". (2) No
reader of the clock in the world: nothing caught it; the watch never starts,
silently (spec:80, "until it has seen a reading it gives nothing"). (3) A
plain module giving its result inside `perform`: works, queued. (4) An event
class not frozen: checker refused (its message names `__hash__`, not
frozen); at run time a clear "is no value". (5) An instance for a class,
`Each(LapSaved(0, 0))`: checker refused; at run time a bare `TypeError` from
`isinstance`, at the first event, as the owner's rule allows (the type
carries it). And a subscription outside `Message`: checker refused.

**Standing parts.** Spec against Python, statement by statement through
"The host", "Monitors", "Traces", the two program pages: none false. The
owed laws match the kernel's notes: thinning in its surviving form (1),
"no part's beside it" (5), the kept-`give` caveat, a source never a place
class, `runOf_congr` (4), the side-by-side law stated and tested (6).
Criteria 1 to 5 met but for a word in 4 (below).

**Worth a unit:** none.

**By hand:**

1. `python/README.md:56-63`: "To run a program" names only `Hold` and
   `Show`. A host of a program that holds a `Sampled` of the clock (the
   canvas, beside it) needs `+ SyncPerformer(Read, read)`, and without it the
   program is given nothing, silently (misuse 2). One sentence and the
   example's third module, as `tea/testing.py:45-49`.
2. `.claude/rationalize.md:61-62`, criterion 4: "the run refuses it always".
   A `Performer` refuses it (`tea/host.py:101-111`); the run does not, and a
   hand-written `Performs` does not (spec:370-376 says so). Read "a
   `Performer` refuses it always".
3. `tea/wire.py:86`: say the remedy, "add the module that defines it to the
   vocabulary".

**Verdict:** done: no finding is worth a unit, the checks pass, and three
sentences want fixing by hand.
