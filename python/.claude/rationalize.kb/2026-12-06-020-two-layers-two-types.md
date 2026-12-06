---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Probe the ways under the checker (`trash/020/nominal.py`, `variance.py`)
- [x] Two layers, two types: library, `ask.py`, tests, README (commit 1/2)
- [x] One rule for giving an event: test seen red, then `Sampling.arrive` (2/2)
- [x] `trash/020/unwrapped.py` rejected; this record

## Decisions

- Ways tried. (a) `Machine` with a defaulted last parameter `Held =
  Subscription[Message]`: fails. Pyright checks a class against a protocol it
  subclasses by its type arguments, not its methods, so `Asker` stays "any
  subscription" whatever its `subscriptions` says (`nominal.py`). (b) Default
  `Held = Each[Message]`: `Canvas` and `Clock` would grow the parameter, past
  `Caused`. (c) Two bases, `tea.Machine` and a plain `tea.Program`, each a thin
  subclass of one generic protocol: works, but every program picks its base
  by layer. (d), chosen: one base, `tea.Machine`; the layer is what a
  program's `subscriptions` annotation says, matched by its methods.
- So `ask.py` changes one annotation, `Sequence[tea.Each[Message]]`; `canvas.py`
  not at all. `tea.Program` (an alias) is what `step` and the pump take: "a
  machine a host runs as it is". `Sampling` takes a `Machine` and returns
  `Each` only, so it is a `Program`.
- The cost is in the library: `Holding[..., Held]`, a twin of `Machine`'s four
  signatures that no program subclasses, for `Monitor`, which must carry its
  machine's layer. Were it a base of `Machine`, (a)'s failure returns.
- `Output` gained `Message`, so the host is handed `Each[Message]`: a frozen
  dataclass is invariant to pyright, so `Each[Message]` is not an
  `Each[object]`. A host reconciling can read `.source` with no check.
- `taken` raises on a subscription neither `Sampled` nor `Each`: two levels only.
- One rule: an arrival (an event, or one waiting for its reading) is given
  once, compared by equality, so events need not hash. Equal `Sampled`s also
  cause one `Read`, not two.

## Open Questions

- Someone else edited `python/` during this unit, unstaged and left as found:
  `canvas.py` lost `@override` on `Clock.subscriptions` (pyright now fails on
  the working tree), and `Machine.subscriptions` became `raise
  NotImplementedError()`. My commits exclude both; their checks were run on
  the index (`trash/020/check-index.sh`).
- `Help.subscriptions` could say `Sequence[Never]`: it holds nothing. Untouched.

## Final report

Checks clean on each commit's tree: pyright 0, ruff, format; pytest 20 passed
(one new test, both its assertions seen red alone). The wire is unchanged.

`trash/020/unwrapped.py`, the monitored `Canvas` given to `tea.Pump` and
`tea.step` unwrapped, is rejected twice, as:

    Argument of type "Monitor[State, Message, View, Never, Subscription[Message]]"
    cannot be assigned to parameter "program" of type "Program[...]"
      "Subscription[Message]" is not assignable to "Each[Message]"

and `ask.ASKER` is `Monitor[int, Ask | Doubled, View, ..., Each[Ask | Doubled]]`:
a monitor is transparent on either layer.

Owed by `spec/`: the pump's host is handed plain subscriptions only.
