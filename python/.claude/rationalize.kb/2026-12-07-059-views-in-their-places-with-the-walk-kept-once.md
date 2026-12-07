---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
