---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/tea/machine.py # Subscription, Each, Machine
  - python/tea/sampling.py # Sampled, Sampling: the outer machine
  - python/tea/loop.py
  - python/tea/pump.py
  - python/tea/monitor.py # a monitor must stay transparent, whichever layer it wraps
  - python/ask.py # holds only plain subscriptions; wrapped by nothing
  - python/canvas.py # holds Sampled; wrapped by Sampling
  - python/.claude/rationalize.kb/2026-12-06-019-a-subscription-is-an-object.md # its Decisions and Open Questions
---

# Two layers, two types

**Parent:** [the plan](../rationalize.md) (twentieth)

## Problem Statement

The owner asked: "how does the less-naive subscriptions() and the inner
edge-only subscriptions() relate? do they have different return types?" They
do not, and that is a gap. There are two layers. A host serves plain
subscriptions (`Each`). A program may also hold derived ones (`Sampled`),
whose meaning is the outer machine `Sampling`: it holds the plain parts and
gives the program the derived events. But both layers' `subscriptions` return
the same type, so:

- nothing says that what `Sampling` returns is plain;
- a program that holds a `Sampled` can be handed to the pump unwrapped, and
  the fault shows only at run time, as a subscription no host serves.

Make the layering a fact the checker checks:

- The pump (and `step`) take only a machine whose subscriptions are plain.
- `Sampling`'s signature says what it does: it takes a machine whose
  subscriptions may be derived, and is one whose subscriptions are plain.
- `ask.py`, which holds only `Each`, runs unwrapped as it does now. A program
  that holds a `Sampled` and is given to the pump unwrapped is a type error:
  show it with a file under `trash/020/` that the checker rejects, and quote
  the error in your Final report.
- A monitor stays transparent on either layer.

Two levels only. A later derived form would be handled by the same outer
machine, not by a third layer.

The constraint that decides how: user code must not read worse. A program's
`class Canvas(tea.Machine[State, Message, View])` should not grow a type
parameter to pay for this, and its `subscriptions` annotation should say what
it holds in words a reader follows. Try the ways you can see (a narrower
interface the pump asks for; a parameter with a default; others) under the
checker, and choose by how `ask.py` and `canvas.py` read. If no way meets the
constraint, stop and report what each costs: do not force it.

Also, since it sits in the same code: `Sampling` gives a program an event once
for each subscription that matches it, where `step` gives it once (019's first
Open Question). One rule for both, with a test.

Commits that each pass the checks. The record last.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
`trash/020/**` (untracked), this file.

## Steps

## Decisions

## Open Questions

## Final report
