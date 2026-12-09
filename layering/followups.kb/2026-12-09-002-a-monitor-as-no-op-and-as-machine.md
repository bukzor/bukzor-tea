---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - layering/followups.kb/CLAUDE.md
  - layering/policy.md
  - layering/python-tea.md
  - python/README.md
  - spec/README.md
  - python/tea/record/monitor.py
---

# A monitor as a no-op at one layer and a machine at another

**Parent:** <https:../followups.md> (wave 1)

## Problem Statement

In `python/tea`, a `Monitor` is placed by name anywhere in a composition of
machines, and writes records to a sink it finds by that name in a
`ContextVar`. The layering policy calls that an effect in a strict layer
(REQUESTS, AUTHORITY; row 7 of `layering/python-tea.md`). The policy's plain
fix, handing the sink in as a value, costs the owner's ruling that a monitor
is placed by name where machines are composed: a monitor deep in a program
would need its sink threaded through every parent.

Asked whether a monitor's write is an effect, the owner answered with a
design, and a question:

> In my vision, we have a "lasagna" of code, whereby monitors are defined as
> noop at one layer, but as a strict layer "machine" (be it tea, mealy or
> moore) at another. Is there a good, cheap way to achieve that duality
> today?

Answer that question for the tree as it stands. You change nothing under
`python/`; you may build a spike under `layering/monitor.d/` that imports
`tea` from `python/` to show a way working.

What the owner needs, findings first, in `layering/monitor.md`:

- **Yes or no, and the cheapest way.** State the duality precisely in the
  tree's own terms: what a monitor is in the layer where it is a no-op (what
  it holds, what its step does), and what it is in the layer where it is a
  machine (its inputs, state, outputs; where its records go, and who writes
  them to a sink). Say which layer is which.
- **The candidates you weighed**, each with what it costs in `python/`
  (files and lines, estimated; name them), what it does to the traces under
  `spec/`, and whether it keeps the owner's two rulings at once: a monitor
  placed by name where machines are composed, and a strict layer that
  performs nothing. Consider at least: the monitor as a marker that one
  interpretation of the composition ignores and another replaces with a
  recording machine; records as outputs that parents pass on (and what that
  asks of every combinator); the present `ContextVar`. Look for whether the
  tree already has a channel or a traversal that makes one of them cheap.
- **A spike** of the best candidate, if it can be shown in a few dozen lines:
  the same composition run unmonitored and monitored, giving the same result,
  with the records produced as values and no ambient state. Rerun by
  `layering/monitor.d/check.sh`.
- **What it settles in the policy**: whether OBSERVATION needs an answer at
  all once the duality exists, and what the policy didn't answer.

Be plain about what you measured and what you predict.

**Scope (only these files):** `layering/monitor.md`, `layering/monitor.d/`,
this file.

## Steps

- [x] Read the brief's reading at `a1d3014`, and every use of `Monitor` and
      `monitoring` in `python/`
- [~] Spike the cheapest candidate in `layering/monitor.d/`, rerun by its
      `check.sh`
- [ ] Write `layering/monitor.md`
- [ ] Final report

## Decisions

## Open Questions

## Final report
