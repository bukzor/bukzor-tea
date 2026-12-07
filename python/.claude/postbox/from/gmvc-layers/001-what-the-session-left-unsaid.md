# What the session `gmvc-layers` left unsaid

> [!DRAFT] agent-authored 2026-12-07 by the session `gmvc-layers`, on closing
> for now. Hypotheses from one reading of `python/` at `1a870c7`, untested.
> Kept for whoever resumes this line once the scorer and layering sprints
> settle. Deliberately not sent to those sprints: a cut should be found from
> their evidence, and these would bias it.

What is already on file elsewhere is not repeated: the pump's cut
([000][pump]), the measure and its scorer, and the layering sprint (the two
entries of 2026-12-07 in `/.claude/todo.kb/`).

## Three observations

- The Python has no general machine. `Mealy` in `tea/machine.py` takes
  `object` and gives a list of messages, for subscriptions alone, and
  `Machine` is not stated as one. The Lean kernel
  (`docs/dev/mealy-kernel/Mealy/Machine.lean`) has `Machine I O` with `seq`,
  `par` and `loopD`, each with its congruence proved. So the layer the Lean
  is built on is the one the Python lacks.
- Three open items each ask for that layer, separately. Composition: unit
  040 recommends `Par`, and brief 014 asks whether it is the kernel's `par`.
  Traces: the owner agreed a trace is a run's inputs and outputs in order,
  which is the kernel's `run`. The pump: the owner's "the state held by the
  pump is an optimization to simulate those machines", which makes a turn a
  machine over raw events. If one layer answers all three, that is evidence
  it is the missing one; if it answers none on trial, this note is wrong.
- A monitor's four records (`Began`, `Updated`, `Showed`, `Held`) mirror
  `Machine`'s four methods. So any change to a machine's shape is also a
  change to `monitor.py`, `trace.py`, the traces under `spec/`, and the
  Lean's and TypeScript's readers of them. That multiplies the cost of each
  design unit. A monitor over a general machine would record one pair, what
  it was handed and what it gave, and would not change with the shape.

## A guess at the layers

Mine, never shown to the owner, and the least supported thing here: a kernel
of machines and their operations; what a program is written with; what a
subscription means; a pure run; an impure shell; an arena's events and
performers; observation. The test of each would be that it is generic in the
types of those above it.

## Where the session disagrees with the plan of record

The coordinator set the layering sprint beside the scorer sprint. I
recommended the scorer first, since its wiring term is what would judge a
layering, and the owner had accepted that tentatively and unreviewed. Theirs
to rule.

[pump]: 000-cut-the-pump-along-purity.md
