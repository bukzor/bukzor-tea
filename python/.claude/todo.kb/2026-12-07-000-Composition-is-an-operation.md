---
managed-by: Skill(llm-subtask)
status: in-progress
---

# Composition is an operation

**Priority:** after the plan's open units (033, 034); before the handoff to the formalization, which would otherwise formalize composition by hand
**Complexity:** a probe, then a ruling, then several units across the Python, the spec and the Lean
**Context:** the owner, 2026-12-07, of the findings in
`../postbox/from/python-formalized-for-tea/001-principles-of-the-prior-art.md`:
"make composition of tea machines an operation with a congruence law", and
"the two-asker probe before any composition operator is designed". Filed by
the session `python-formalized-for-tea`; the wording below is its own.

## Problem Statement

Every rigorous system in the prior art makes composition an operation: putting
two programs together gives the same kind of thing, and replacing a part with
an equivalent one provably gives an equivalent whole. The kernel has this
(`seq`, `par`, `loopD`, each with a congruence). Tea machines do not: they
"compose by hand", so there is no operation a law could be stated of.

## Current Situation

`python/canvas.py` is the one composite: `Canvas` holds a clock and a help in
fields, lists their subscriptions in its own, and routes each message by its
value. Nothing checks that a parent hands a part what the part's
subscriptions give.

One principle of ours may stand in the way: an event is an instance of its own
class, with no mapper, and a message is given by value. So two instances of
one part that both cause `Double` are both given every `Doubled`, and cannot
tell their own apart unless the cause carries a name that its performer
echoes. Unprobed. The canvas does not show it: its clock causes nothing, and
it holds one of each part.

## Proposed Solution

Not designed, by the owner's word: the probe first.

How the prior art tells one instance from another, as a range of options for
the step after the probe:

- Elm: a mapper on the way out and in (`Cmd.map`, `Sub.map`), which the
  owner's rulings have so far declined.
- The BEAM: an address per instance, which the sender names.
- Lustre: wires; an instance is where it is connected, and has no name.
- Algebraic effects: the handler nearest the instance answers it.
- Cycle.js: `isolate`, which scopes a component's sources and sinks by a
  name the runtime adds and strips.

## Implementation Steps

- [x] The two-asker probe, in `trash/`: a parent that holds two `Asker`s, run
      on the host with the doubler. Say what each is given, and what the least
      change is that lets each be given only its own results.
  - [x] The same for two parts that hold the same subscription and cause
        nothing (two clocks), where by-value giving may be all that is wanted.
  Done: `../rationalize.kb/2026-12-07-040-two-askers-probed.md`, its Final
  report; the trees are in the repository's `trash/040/`.
- [x] Take the probe to the owner with the cost and benefit of "an event is
      its own class, with no mapper": kept, dropped, or moved to another level
      (the owner, 2026-12-07: "consider cost/benefit of dropping or pushing to
      a deeper/higher level of abstraction").
- [x] Before the design is built on, set the surviving option beside the
      kernel's operations (`docs/dev/mealy-kernel/Mealy/Machine.lean`: `seq`,
      `par`, `loopD`, each with its congruence proved). An operation that is
      one of the kernel's has its law by inheritance, so the congruence is a
      criterion of the design and not its last step. The kernel session
      answers this, reading only:
      `/docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-014-is-par-the-kernels-par.md`.
      (The coordinator, 2026-12-07, on `python-formalized-for-tea`'s
      suggestion; vetoable.)
  Done, for `Par` by position: yes. It is the kernel's `par` between two pure
  functions, so its congruence is inherited and needs no premise about the
  host: `/docs/dev/mealy-kernel/docs/tea-par.md`, checked by Lean. It asks two
  things of the design. The spec states the host's rule, that performing
  commutes with placing, since "each part is given its own" rests on it. And
  the law reaches through a hand-written parent only if the parent passes a
  part's state to that part's four functions and never inspects it, which
  `Canvas` reading `self.help.bindings` breaks today.
- [x] Design the operation, from the ruling. It is given tea machines and
      gives a tea machine.
- [x] Rewrite `Canvas` with it; the traces of the canvas do not change.
- [x] State the congruence for the formalization: a composite of parts each
      equivalent to another's, with equal first subscriptions and view, is
      equivalent to that other composite. Add it to
      `2026-12-06-000-The-formalization-follows-the-Python.md`. The kernel's
      note defines the equivalence with the first view and subscriptions
      inside it, which drops that premise.

Built by unit 044 (`../rationalize.kb/2026-12-07-044-par.md`), on the owner's
word of 2026-12-07 that the choices are not theirs to make: "What I care
about: formalism is rigorous and simple, implementation is useful and
usable." `tea.Par`, by position, binary. The canvas's traces changed, by
placement only. The congruence is in `spec/README.md`, "What the
formalization is owed".

## Open Questions

- Whether one operation is enough, or the kernel's three each have a tea
  form.
- Whether composing by hand stays allowed beside the operation. The kernel
  session recommends yes, under the rule above for hand-written parents.
- Whether the canvas's traces may change. The step above says they do not; the
  probe found that 12 lines do, each frame message becoming `First(...)`. The
  kernel session recommends letting them change, and against an equivalence
  that erases placement.

## Success Criteria

- [x] A part can be replaced by an equivalent part with no change to its
      parent's code or traces, and the spec says so as a law.
- [x] Two instances of one part run in one parent, each given its own.
- [ ] Counter-plus-HTTP, which the owner asked for beside the canvas, is
      written with the operation. Its causes have results, so it meets in a
      program what the two askers probe as a toy. (The coordinator,
      2026-12-07, on the same suggestion; vetoable.)

## Notes
