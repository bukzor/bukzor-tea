---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's two sentences, 2026-12-07
  - python/.claude/rationalize.kb/2026-12-07-058-a-views-inputs-placed-probed.md # its Final report; its trees are trash/058/
  - docs/dev/mealy-kernel/docs/tea-view-inputs.md # the kernel session's answer to the same question, written blind to 058; read only
  - python/tea/ # par.py, host.py, wire.py, trace.py, monitor.py
  - python/canvas.py
  - python/counter.py
  - spec/README.md # "Composition"
  - measure/README.md # read only
---

# Views in their places, with the walk kept once: the form neither probe built

**Parent:** [the plan](../rationalize.md) (fifty-ninth)

## Problem Statement

Two accounts of one question, each blind to the other, disagree. Unit 058
recommends that `Par.view` map each input a view marks (its C). The kernel
session recommends that `Par` show each part's view in its place,
`(First(v1), Second(v2))`, the arena wrapping what it gives in each place
it passed (the kernel's B, which is 058's A; 058's B is a different thing).
They agree on the facts: marking costs every author a marker, erases the
input's type and fails silently when forgotten; placing costs every arena
a walk and fails silently when an arena forgets or a parent drops the
wrapper.

The kernel names a form neither built: the walk kept once in `tea/`, as
`Performer` keeps the placing rule once for modules, and a wire vocabulary
read by place, which then also lets two parts that each define `View`
share a trace with no name on the wire changed. Build that one form, as a
copy of `python/` and `spec/` at `HEAD` under `trash/059/P/`, until its
checks pass, and try to break it. Nothing in the real tree changes but
this file.

- The walk: what is the least thing in `tea/` that an arena's author uses
  so that they cannot give a view's input unplaced by forgetting? Try
  forms (a function over a view that yields each leaf with the `give` that
  places; a `Show` module wrapper; a view type with one method) and take
  the plainest. An arena that ignores it should be refused by the checker
  if a type can do that: `First[V]` is not `V`.
- Hard cases, each a test: two counters; three nested; a hand-written
  parent that lays its two counters out swapped inside a view of its own
  (what must it write, and does the checker tell it when it drops a
  place?); that parent itself beside a counter under a `Par`; the canvas,
  given an on-screen button in one part; a machine alone whose own view is
  a pair of buttons; a key the world gives, held by two parts.
- The vocabulary by place: a trace of `Par(Asker(), CANVAS)` (two
  `View`s), and of a nested `Par` with a collision at depth two, written,
  read back, replayed. The subscription inside `InPlace`. A hand-written
  parent that unwraps. Where it cannot work, say so; say whether
  qualifying on collision (058's `collision/`) is still needed beside it.
- Then the same hard cases on 058's `C/` (copy it to `trash/059/C/`), so
  the two are compared on one set.

Report, at most 80 lines: one table, the two forms by the hard cases
(right, refused by the checker, refused at run time, or silently wrong);
for each, lines in `tea/`, the scorer, traces changed, what an author of a
program, of a parent and of an arena writes, the sentence left unchecked,
the spec sentences that change (old beside new). Then which you would
take, by the owner's two sentences, and the strongest case against.
Commit this file only; do not push.

**Scope (only these files):** this file; `trash/059/**` (untracked).

## Steps

Read at `9750223`; `python/` and `spec/` unchanged since 058's `be54054`.
Trees: `trash/059/{base,P,C}/{python,spec}`, each passing the checks.

- [x] `base/` (HEAD, 90 tests) and `C/` (058's, copied with its probe)
- [x] `P/`: `Par` shows each view in its place; the walk kept once in `tea/`
      (`Placed.within`); `hard_test.py`, 10 cases
- [x] `P/`: the vocabulary read by place; `vocab_test.py`, 3 cases; 103 pass
- [x] `C/`: the same hard cases, `hard_test.py`, 8; 104 pass
- [x] `lines-*.out`, `traces-*.out`, `compare-*.out`; the record

## Decisions

- The walk is a method of the place, `Placed.within(give)`: what it places,
  and `give` in its place. `Performer` now uses it for a placed cause, so
  the placing rule is kept once for causes and views. Weighed, not built: a
  free function (loses the view's type) and a `Show` module wrapper (it can
  unwrap only the top; an arena lays out the rest). `Placed` became generic
  for it, and `Give` moved to `machine.py` beside `Event`.
- The vocabulary by place is one rule, no place named in `wire.py`: an
  instance's fields are read in the vocabulary given for its class
  (`Vocabulary(classes, within={First: v1, Second: v2})`), else in its own.
- The subscription inside `InPlace` is read at the level where `InPlace`
  stands. Reshaping it to `InPlace(First(s))` needs a `cast`; not built.
- "The canvas, given an on-screen button in one part": its help shows a
  "?" that names the world's key-down, meant to work as the key does.

## Open Questions

1. `.value` is the bypass: the same keystroke drops a place on purpose (a
   parent saying "this is mine or the world's") and by mistake (an arena).
   Naming the field `_value` would make the checker refuse it outside
   `tea/`, and would change every placed record on the wire. Not built.
2. `_placed` exists only because pyright types `type(self)` as taking a
   `Value`.

## Final report

Checks pass in `P/` (103) and `C/` (104). Nothing outside this file and
`trash/059/` changed.

| Hard case | P: views placed, `within` | C: inputs marked, mapped |
| --- | --- | --- |
| two counters | right | right |
| three nested | right | right |
| parent lays two out swapped | right; a place forgotten is refused by the checker (2 errors) | right; the parent writes nothing |
| that parent beside a counter | right | right |
| canvas, "?" in its help | right, the parent writing `help.value`; keeping the place: silently wrong | silently wrong: `Second(KeyDown)` reaches no one |
| a machine alone, view a pair | right; beside a counter, right | right; unmarked beside a counter, silently wrong (both count) |
| a world's key, two parts | right | right |
| an arena that unwraps by `.value` | silently wrong (both count) | n/a |
| two `View`s, `Par(Asker(), CANVAS)` | right, read by place, replayed | needs 058's `collision/` |
| collision at depth two | right | as above |
| a parent that unwraps two `View`s | refused at run time (`ValueError` reading) | as above |

| | P | C |
| --- | --- | --- |
| `tea/`, not tests | +72 -39 (`within` 9, `Vocabulary` 13, the rest moves) | +41 -6 |
| scorer | 360 to 371 (`within` 6, `_placed` 3, `Par.view` +2) | 360 to 373 |
| traces | 17 lines: 11 `two-side-by-side`, 6 `counter-and-book`, views only | 6, `counter-and-book` |
| a program writes | nothing | `tea.Input(e)` per input, the field typed `tea.Input` |
| a parent writes | keeps `First[V]` in its view's type, or `.value` to drop it | nothing; it cannot drop a place |
| an arena writes | `v, give = placed.within(give)` at each place | `input.event` |
| unchecked | "an arena gives what a view names through the `give` `within` handed it, never after `.value`" | "a view marks every input"; an unmarked one reaches everyone |

The wire under P: a `Par`'s `Showed` holds `[{"First": {"value": V1}},
{"Second": {"value": V2}}]`; nothing else changes. Its subscriptions in
`InPlace` read right only while parts' subscription classes do not share a
name (tea's do not). Where a parent unwraps, qualifying on collision is
still needed beside it.

Spec, "Composition", under P (old, then new):

- "`view((s1, s2))` is `(first.view(s1), second.view(s2))`." /
  "... is `(First(first.view(s1)), Second(second.view(s2)))`."
- "A part's own causes are in its own place" / "A part's own outputs,
  what it causes and what it shows, are in its own place".
- New beside "Performing commutes with placing": "So does showing: whoever
  shows `First(v)`, alone or within a view, shows `v` and gives what
  follows in that place (`Placed.within`, which `Performer` uses too)."
- New in "the wire": "a value in a place is read in that place's
  vocabulary, if one is given".

Under C: the view line becomes `(inputs_placed(First, v1), ...)`, and "a
view marks each input as `tea.Input`" is new.

**I would take P.** Rigorous and simple: `Par` places all four outputs
alike, one law ("what follows a part's output is given in its place")
kept by one method that causes and views share, and the types say where
each view is (`First[V]` is not `V`); no marker erases an input's type.
Useful and usable: a program's author writes nothing, a parent that
forgets a place is refused by the checker, a parent can say an input is
its own or the world's (the canvas's "?", which C cannot do without
rebuilding the view), and parts written apart share a trace with no name
changed.

**The strongest case against:** P's guarantee ends at the unwrap. The
checker forces every reader of a composed view to unwrap, but `.value`
and `within` both pass, so an arena that takes the short way is silently
wrong, as C's unmarked input is; and a generic renderer over `object` is
checked not at all. Every typed reader of a composed view now writes an
unwrap (tests +7 lines). And the vocabulary by place fails exactly where
a parent unwraps, so two mechanisms remain where C needs one.
