---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's two sentences and three kinds of failure, 2026-12-07; "Vetoable, not waiting" item 20
  - python/.claude/rationalize.kb/2026-12-07-059-views-in-their-places-with-the-walk-kept-once.md # the form, built and compared; its Final report
  - trash/059/P/ # the built form: port it from here, and its tests of the hard cases
  - python/.claude/rationalize.kb/2026-12-07-058-a-views-inputs-placed-probed.md # gap 2: names qualified on collision, trash/058/collision/
  - docs/dev/mealy-kernel/docs/tea-view-inputs.md # the law in the kernel session's words; read only
  - python/tea/
  - python/canvas.py
  - python/counter.py
  - python/traces.py
  - spec/README.md
  - python/README.md
  - measure/README.md # read only
---

# Views in their places

**Parent:** [the plan](../rationalize.md) (sixtieth)

## Problem Statement

Land the chosen form (the plan's vetoable item 20) in the real tree. An
input a part's view names is given to that part alone, because `Par` shows
each part's view in its place and whoever shows a placed view gives what
follows it in that place. `trash/059/P/` is this, built against the tree as
it still stands, with tests of the hard cases: port it, do not redesign it.

- **The law, in the spec.** "Each part is given what follows its own
  causes" becomes its own outputs, what it causes and what it shows. One
  rule, `Placed.within(give)`, for a placed view and a placed cause. State
  what nothing checks as premises where the author who must keep each will
  read it: an arena gives what follows a placed view through `within`; a
  hand-written parent keeps each part's view in its place or routes what
  follows it itself.
- **The limit 059 found.** An arena that unwraps a place by `.value` gives
  to everyone, silently, and the checker cannot tell. Try to close it at a
  fair price (can what a place holds be reached only through `within`,
  with a parent's legitimate unwrapping given its own plain name?). If
  nothing is worth it, the premise above stands, said plainly.
- **The vocabulary read by place**, as built; and names qualified on
  collision only if still needed for a parent that unwraps two `View`s:
  weigh it, and if its price in `wire.py` is more than that case is worth,
  leave the case refused with a message that says what to do.
- **Two counters side by side** become a test in the real tree, with the
  other hard cases from `trash/059/P/`. The canvas gains nothing it does
  not need.
- **The traces**: 17 lines of two traces are expected to change, in views
  only. Any other line that changes is a finding.
- **`tea/host_refused.py`** is a fixture the type checker reads, not
  design: rename it so its name says it is test support (the scorer's
  rule, `measure/README.md`, "The model"), with `pyproject.toml`'s exclude
  and the test that copies it.
- The README: a host's `Show` module with `within`, in the three-line host.

Score `python/tea` before and after. Commits that each pass the checks:
the form with its tests, spec and traces together; the rename; the
sentences. The record last. Do not push. In the Final report: every spec
sentence about a law or a premise that changed, old beside new; the trace
lines changed, counted by file; and what you decided on `.value` and on
collision, each with its reason.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/060/**` (untracked).

## Steps

Read at `181a80f`, equal to `trash/059/base/`. Scratch: `trash/060/`.

- [x] The form, its tests, the spec, the traces; `.value` and collision
- [x] The rename; the README; the score; the record

## Decisions

- `.value` stays. Any plain read a parent may use to drop a place, an arena
  may use too: the checker cannot tell them apart, so a private field only
  renames the bypass, at the price of 36 trace lines and every read. The
  premise is stated where its keepers read it: `Placed.within`, `Machine`'s
  duties of a parent, the spec's "Composition", the README.
- Collision qualifying not built: only a hand-written parent that unwraps two
  classes of one name needs it, at 058's price (`wire.py` +41 -25, `encode`
  and `as_json` take the vocabulary, a program's records read differently in
  company). Refused: `vocabulary`'s error now says to read by place, which
  needs the places kept, or to rename one.
- Hard cases in `counter_test.py`, `canvas_test.py`, `traces_test.py`,
  `tea/wire_test.py`; 059's `Keys` dropped for `Increment()`.
- `test_host_refused.py`, not `host_refused_test.py`: pytest collects
  `*_test.py` here, and `x_test.py` names the test of `x.py`.

## Open Questions

1. Owed by others, to file: two traces' views changed (the TypeScript's and
   the Lean's fixtures); `Par`'s view is placed (`tea-view-inputs.md`'s B).

## Final report

Checks pass: 104 tests (90 before). Commits: the form `483190f`, the rename
`7af9af5`, the README `b585672`.
Scorer (`trash/060/compare.out`): 360 to 371 by the form (`within` 6,
`_placed` 3, `Par.view` +2), to 355 with the fixture no longer scored.

Traces: 17 lines, views only: `ask/traces/two-side-by-side.jsonl` 11,
`counter-and-book/traces/clicked-up-up-down.jsonl` 6. The wire: a `Par`'s
`Showed` view is `[{"First": {"value": V1}}, {"Second": {"value": V2}}]`.

Spec (`spec/README.md` unless named), old / new:

- "`view((s1, s2))` is `(first.view(s1), second.view(s2))`." / "... is
  `(First(first.view(s1)), Second(second.view(s2)))`."
- "Performing commutes with placing." / "..., and so does showing", with
  "whoever shows `First(v)`, alone or within a view, shows `v` and gives what
  follows it in the same place", kept by one rule, `Placed.within(give)`.
- "A part's own causes are in its own place, so each part is given what
  follows its own causes" / "A part's own outputs, what it causes and what it
  shows, are in its own place, so ... its own outputs".
- New premise: an arena gives what follows a placed view through `within`;
  one that unwraps by `.value` gives in no place, to every part, silently.
- New premise, of a parent held by hand: it shows each part's view in its
  place or routes what follows itself; the checker refuses one that forgets
  a place, not one that drops it by `.value`.
- The wire: new, "a vocabulary may name, for a class, the vocabulary its
  instances' fields are read in: for a place, its part's".
- Owed 5: "performing commuting with placing ... the causes of a part beside
  it" / "performing and showing ... the outputs". Owed 6: "views, paired" /
  "views, placed, the views paired".
- `ask/README.md`, `canvas/README.md`: their views, placed and unwrapped.
