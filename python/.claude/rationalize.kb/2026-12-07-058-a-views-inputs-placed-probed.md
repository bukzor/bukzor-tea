---
managed-by: Skill(llm-subtask)
status: done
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

Read at `be54054`. Every tree is `trash/058/<form>/{python,spec}`, from
`git archive HEAD`; each passes the checks (`check-<form>.out`).

- [x] `base/`: HEAD, with `probe_test.py` and `gap2_test.py` (95 tests):
      one click of the first counter's "+" shows (1, 1)
- [x] gap 1: `A/` 96, `B/` 96, `C/` 96, `D/` 98 tests; each `probe_test.py`
      runs two counters, three nested, counter and book, a parent that
      reshapes its `Par`'s view, and the canvas beside a keypad whose view
      names a key
- [x] traces regenerated (`tracediff.sh`), lines (`linediff.py`), the
      scorer (`score-*.out`, `compare-*.out`)
- [x] gap 2: `qualified/` and `collision/` on `base/`, `keyed/` on `A/`
      (91 each); `keyed-on-C-refuted/` shows keyed cannot read C's views
- [x] 056; the laws; the record

## Decisions

- A and B have `Par` show each view in its place, `(First(v1), Second(v2))`:
  the only way an arena or a performer can find a part's view without the
  host knowing the program. A `Show(view, places)` would need that.
- B splits the `Show` in `Performer`, not in `Changes`: there, a part's
  `Show[V1]` is no `Show[View]`, and the host's types break. Even so the
  module of `Show` is handed parts' views, so it is typed `Show[object]`
  (`Show` made covariant) and the test world lost its view type.
- C and D mark an input with a library class, `tea.Input(event)`: nothing
  else tells an input from an event shown as data. Not generic: rewritten,
  its event's type changes, which no type follows without a cast.
- D is the kernel's sketch, both steps, ported to HEAD, with C's marking
  carrying the address, `Input(event, to)`: an address alone places nothing
  a view names. `Address` moved to `machine.py` for `Input`. The sketch's
  two `Each(First)` tests are dropped: since 052 HEAD refuses them.
- A probe asserts what its form does, failures included (A, B: the
  reshaping parent shows (1, 1)), so no test fails by intent.

## Open Questions

1. In every form an input a part's view names reaches that part only. At
   HEAD the keypad's on-screen space ran the canvas beside it; in A to D it
   does not, and no part can name an input for its parent or the world.
   Proposed as a criterion only if a program needs it (D could say it:
   `Input(event, to=None)`).
2. C rebuilds the whole view at every `view` call, once per depth of `Par`;
   Elm's `Html.map` is lazy. A view class with an `init=False` field or its
   own `__init__` is rebuilt wrong, silently.
3. Under `collision/`, `same` still compares by bare name.

## Final report

Checks pass in every tree. Nothing outside this file and `trash/058/`
changed. Lines are `tea/` outside tests, added/removed; the scorer is
`tea/` (HEAD 360, heaviest 29 `Pump.__init__` in all). Traces: lines of
HEAD's 111 that change.

**Gap 1.** HEAD: one click of the first's "+" shows (1, 1). Each form below
shows (1, 0), places a click of three nested counters' middle one, and runs
the counter beside the book; the canvas's traces are unchanged in all, and a
key the world gives in no place still reaches every part that holds it.

| Form | `tea/` | Scorer | Traces | The author writes | Unchecked | Laws |
| ---- | -----: | -----: | -----: | ----------------- | --------- | ---- |
| A, the arena places by view position | +13 -7, and a 20-line walk in every arena | 362 (+2) | 17 (`two-side-by-side` 11; `counter-and-book` 6) | program: `.value` to read a part's view (the canvas, 1 line); arena: walks the view and wraps what it gives in each `First`/`Second` it passed | "An arena places what it gives from a view by each place it lies in, and a parent that reshapes a `Par`'s view keeps each in its place": the reshaping parent shows (1, 1) | `view` gives `(First(v1), Second(v2))`; 6: views paired, placed |
| B, `Par` shows views placed; the performer's rule places | +37 -11 | 370 (+10) | 17, as A | arena: keeps the `give` handed with each `Show`; its module of `Show` is handed a part's view alone, not told whose, so it cannot lay two parts out, and is typed `Show[object]`; every test reading a shown view lost its type | as A, and "a tuple of placed values is a `Par`'s view" | as A; performing commutes with placing gains a clause for `Show`, unproven |
| C, `Par.view` maps inputs (`Html.map`) | +41 -6 | 373 (+13) | 6 (`counter-and-book`'s views) | program: `Button("+", tea.Input(Increment()))`, the field typed `tea.Input`; arena: gives `input.event`, knows no place | "A view names each input as `tea.Input`; an event named otherwise reaches everyone"; a view is tuples and frozen dataclasses | `view` gives `(inputs_placed(First, v1), ...)`, a pure function of the part's view: congruence and 5 unchanged; 6 gains "inputs placed" |
| D, place beside the event, with C's marking | +134 -66 | 391 (+31; `Run.step` 10 to 14) | 6, as C, `"to": ["First"]` | as C, and the arena gives `event, to=input.to`; a module's `give` is a protocol with `to` (`list.append` no longer is one); the world addresses a part by `to=`, not `First(...)` | as C | as in `tea-places.md`: PARENT_CAUSES unconditional; "at any depth" and the reading-in-place assertion go; 5's "an event in its place as the value placed" and 6's share become addresses; 1 keeps a reworded qualifier |

D alone places nothing a view names: it changes how a place is held, not
who places an input, and pairs with A, B or C. Here it is C's mapping on
addresses, so C against D isolates the substrate, which is PLACE_BESIDE's
choice. No form makes an existing placing rule unnecessary except D.

The 056 stopwatches did not meet gap 1: the reviewer's script placed each
input by hand (`tea.First(KeyDown())`), as an arena that knows the
program's shape, and the stopwatch's view names no input, so nothing a
view named was ever given.

**Gap 2.** `gap2_test.py`: a trace of `Par(Asker(), CANVAS)`, two `View`s,
written, read back, replayed. HEAD cannot build its vocabulary.

| Form | `tea/` | Traces | A reader sees | Sits with |
| ---- | -----: | -----: | ------------- | --------- |
| qualified | +21 -21 (`wire.py`, `trace.py`) | 111 of 111 | `{"tea.monitor.Showed": ... [{"ask.View": ...}, {"canvas.View": ...}]}`, `"source": "tea.host.Started"`: every name a module path, so moving a class changes the wire; criterion 5's "a trace names no module" breaks | any |
| on collision | +41 -25; `encode`/`as_json` take the vocabulary | 0 | bare names, `ask.View` and `canvas.View` only where they collide: the same program's records read differently in company | any; best C or D |
| keyed by part | +18 -9 on A (`Vocabulary` a tree) | 0 beyond A's 17 | bare names; a value under `First` is read in the first part's vocabulary | A or B only: a view not in a place cannot be read (`keyed-on-C-refuted/`); a part's subscription inside `InPlace` is read at the top |

**Recommendation: C, with names qualified on collision.** Usable: it is
the one form where a host's author knows nothing of places, and where a
parent that reshapes its `Par`'s view still routes (A and B show (1, 1));
B leaves a renderer unable to tell two parts apart, A puts a walk in every
arena. Rigorous and simple: one pure function in `Par.view`, so the
congruence holds as stated, and no existing trace but six view lines
changes; collision-qualifying changes none and names a module only where
two classes would otherwise be one. D is the substrate question, separate:
if it is taken, C's `Input` gains `to`, as `D/` shows.

**The strongest case against:** C trades a silent wrong for a silent
omission. An input not marked `tea.Input` reaches everyone exactly as
today, and the marker erases the input's type (a button no longer says it
gives a counter's message), where A and B need no marker and keep it. And
the wire of collision-qualifying depends on what a trace is read with,
where keyed (with A) keeps every name bare and lets parts written apart
never meet in one vocabulary.
