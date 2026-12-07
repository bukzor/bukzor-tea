---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's two sentences, 2026-12-07; the rulings; "Vetoable, not waiting" items 11, 12, 17, 18
  - python/.claude/rationalize.kb/2026-12-07-057-counter-plus-http.md # Open Questions: the two gaps
  - trash/057/ # probe.py, probe.out
  - docs/dev/claims.kb/generalized-mvc.md # only VIEW_INPUTS_UNPLACED, VIEW_INPUTS_MEND, VOCABULARY_COLLIDES, PLACE_BESIDE; read only
  - python/tea/ # par.py, host.py, run.py, machine.py, wire.py, trace.py, monitor.py
  - python/canvas.py
  - python/counter.py
  - python/book.py
  - python/traces.py
  - spec/README.md # "Composition"; "What the formalization is owed"
  - docs/dev/mealy-kernel/docs/tea-places.md # with tea-places.sketch.patch; read only. Open NO note in that directory other than tea-par.md, tea-run.md, tea-thinning.md and tea-places.md
  - trash/052/second-step.patch
  - python/.claude/rationalize.kb/2026-12-07-040-two-askers-probed.md # the form of a probe of forms
  - measure/README.md # read only
---

# A view's inputs, placed: the forms probed

**Parent:** [the plan](../rationalize.md) (fifty-eighth)

## Problem Statement

Unit 057 found that `Par` places messages, causes and subscriptions but not
the inputs a part's view names: in `Par(Counter(), Counter())` one
counter's "+" names `Increment()`, and given as named it reaches both. And
that two modules which each define a class of one bare name (`View`) cannot
share a wire vocabulary, so parts written apart cannot share a trace.

Probe the forms. Build nothing in the real tree: each form is a copy of
`python/` and `spec/` at `HEAD` under `trash/058/<form>/`, changed until
its checks pass, so each is a real candidate and not a sketch. The choice
among them is the coordinator's of this plan, made later from your record,
from a second account written blind to yours, and from the kernel
session's answer. Do not open any note under `docs/dev/mealy-kernel/docs/`
other than the four named above.

**Gap 1, at least these forms**, and any better one you find:

- A. The host places an input by its view's position: the world's `Show`
  module is handed, or can work out, the place of each part's view, and
  what it gives from a part's view it gives placed.
- B. `Par` gives each part's view in its place, so the rule a performer
  already has for a placed cause covers a placed `Show`, and what follows
  it is given in its place.
- C. The view is mapped, as Elm's is (`Html.map`): `Par.view` rewrites
  each input a part's view names into its placed form. Say what a view
  must then be for `Par` to find the inputs in it.
- D. The place beside the event: the kernel's sketch (both steps), with
  `trash/052/second-step.patch`. Events are never wrapped; whom one is for
  is an address beside it.

For each: run it on `Par(Counter(), Counter())` (one click of the first's
"+" shows `(1, 0)`), on `Par(Counter(), Book())`, and on the canvas, whose
hand-written parent has a keymap; say what each program's author and each
host's author must now write or know; whether an input that names an event
of the world (a key, not a click on a part) still reaches every part that
holds it; what happens to the placing rules already there (does the form
make any of them unnecessary?); what the existing traces lose or gain, by
diff; the scorer's reading of `tea/` before and after; what it leaves
unchecked, as a sentence an author must keep; and what it costs the laws in
"What the formalization is owed" (which sentences change, old beside new).

**Gap 2**, with it, since both change the wire: forms for a vocabulary of
modules whose classes share a bare name (qualified names on the wire;
names qualified only on collision; a vocabulary keyed by part), each with
its diff to the existing traces and what a reader of a trace then sees.
Say which form of gap 1 each sits best with.

**Also, because it bears on the choice:** unit 056's reviewer ran two
stopwatches side by side and reported it right. Read `trash/056/` and say
in a sentence why that did not meet gap 1.

Report in the Final report, at most 120 lines: one table, a row per form of
gap 1 (lines changed in `tea/`, scorer, traces changed, what the author
writes, what stays unchecked, laws changed); the same for gap 2; then your
recommendation with its reason by the owner's two sentences, and the
strongest case against it. Commit this file only; do not push.

**Scope (only these files):** this file; `trash/058/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
