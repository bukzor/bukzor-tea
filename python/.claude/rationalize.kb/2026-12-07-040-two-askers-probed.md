---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/todo.kb/2026-12-07-000-Composition-is-an-operation.md # the task this probe is the first step of; the owner's words in it
  - python/.claude/postbox/from/python-formalized-for-tea/001-principles-of-the-prior-art.md # principle 4, and "An event is an instance of its own class, with no mapper"
  - python/.claude/rationalize.md # the owner's rulings: what has been declined, and why
  - python/ask.py
  - python/canvas.py
  - python/tea/ # machine.py, pump.py, host.py, sampling.py
  - spec/README.md
---

# Two askers, probed

**Parent:** [the plan](../rationalize.md) (fortieth)

## Problem Statement

The owner, 2026-12-07: "make composition of tea machines an operation with
a congruence law", and "the two-asker probe before any composition operator
is designed". This unit is that probe and nothing more. It designs no
operator and changes nothing under `python/` or `spec/`. Another unit is
editing `python/tea/host.py` and its neighbours while you run: copy what
you need into `trash/040/` at the start and work there.

**Probe 1, two askers.** A parent, written by hand as `canvas.py` composes
its parts, that holds two `Asker`s, run on the host with the doubler. Say
what each is given. Then find the least change that lets each be given only
its own results, trying at least these, each as a small runnable tree with
its diff counted and its cost to a program's author, a host's author and
the spec stated:

- the cause carries a name and its performer echoes it (no library change);
- a mapper on the way out and in (Elm), which the owner's rulings have so
  far declined: say exactly which ruling, and what it would cost to move;
- scoping by a name the runtime adds and strips (Cycle.js's `isolate`);
- an address per instance (the BEAM);
- position, with no name (Lustre's wires);
- any other you find is less.

**Probe 2, two parts that cause nothing.** Two clocks, or two parts holding
the same subscription. Is by-value giving all that is wanted there? Say
what a parent must write, and whether anything checks that a parent hands a
part what the part's subscriptions give.

**Then, from both:** what an operation would have to be given and give (the
owner: "It is given tea machines and gives a tea machine"), stated as the
least signature each surviving option implies, without building it; whether
`Canvas` rewritten with it would keep its traces; and the congruence each
would let the spec state. And the cost and benefit of "an event is an
instance of its own class, with no mapper": kept, dropped, or moved to
another level (the owner: "consider cost/benefit of dropping or pushing to
a deeper/higher level of abstraction").

This goes to the owner for a ruling, so write the Final report for them: a
table of the options (what a program's author writes, lines changed, what
is given up), then your recommendation in three sentences, then what you
could not settle. At most 100 lines.

**Scope (only these files):** this file; `trash/040/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
