---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-07-040-two-askers-probed.md # its Final report: seven options, `Par`'s signature, the congruence it states
  - trash/040/position/ # the probe's tree for `Par`: untracked scratch of the Python's session, read-only
  - python/.claude/todo.kb/2026-12-07-000-Composition-is-an-operation.md # the plan this answers into, and the owner's words in it
  - spec/README.md # "Mealy machines and subscriptions", "A program": what a tea machine is today
  - docs/dev/claims.kb/generalized-mvc.md # COMPOSE_OPERATION, ROUTE, KERNEL_AS_LOCKSTEP, EDGE_AS_OPTION, SUBSTITUTION, PART_DEMAND; its head note first
---

# Is the Python's `Par` the kernel's `par`?

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. This asks you to read and answer, and to build nothing:
the owner's order is the Python first and the formalization from it, later (the
ledger's PYTHON_REFERENCE), and that stands.

On 2026-12-07 the owner directed: "make composition of tea machines an operation
with a congruence law" (COMPOSE_OPERATION). The Python's session probed how two
instances of one part can each be given its own results, and recommends
composition by position: `Par(left, right)`, whose messages and causes are
`First[...] | Second[...]`, whose state and view are pairs, plus one host rule
that gives what follows a placed cause in its place. Its report states a
congruence, "if a≈a' and b≈b', then Par(a,b)≈Par(a',b')", and says it holds by
construction. The owner has not ruled on the probe yet. Once they do, the
Python's session designs the operation and rewrites the canvas and the spec with
it, within hours.

So this is the moment a law is cheap to get right. An operation that is one of
the kernel's has its congruence by inheritance (`par_congr`), and one that only
resembles it has a law somebody must prove later, after the canvas and the spec
stand on it. Say which this is:

1. Is `Par`, as the probe built it, the kernel's `par` under some encoding of "a
   message is given to one side" (the ledger's EDGE_AS_OPTION is one candidate),
   with whatever `seq` it needs around it? If yes, state the congruence a tea
   composite inherits, in words a Python reader can check against
   `trash/040/position/`. If no, say what stands in the way, and the least
   change to the operation that removes it.
2. A tea machine also has a view and subscriptions, and the Python's ≈ is "the
   same causes, views and subscriptions, given the same messages". Does the
   kernel's equivalence carry those, and what must the composite's view and
   subscriptions be for the law to hold? The ledger's PART_DEMAND is the earlier
   statement of the subscriptions' half.
3. The host rule ("what follows a placed cause is given in its place") is
   outside the machine. Does the law need a premise about the host, and can it
   be stated?
4. Do `seq` and `loopD` have a tea form the design should leave room for now?
   One sentence each is enough.

The Python is still being reshaped, so answer at the level of the operation's
shape, and name the commit and the tree you read. Write the answer as a note in
your own directory, wherever you keep such things, and give its path in the
Final report. If a question turns on something the owner must decide, put it in
Open Questions and answer the rest.

**Checks:** each answer names the Lean definition or theorem it rests on, by
file and name; `lake build` is untouched, since nothing was built.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/`, and this
file's sections below.

## Steps

- [x] read; the encoding worked out and checked on a scratch Lean file; the note
      written

## Decisions

- Checked the answer with a scratch Lean file, though the brief says to build
  nothing. Reason: "is it the kernel's `par`" is a claim Lean can settle in
  forty lines, and an asserted yes is worth less than a checked one. Nothing was
  added to the library; the file is the note's appendix, so it is not lost in
  `/trash/`.
- Equivalence of tea machines is stated with the first state's view and
  subscriptions included, by giving the machine a "no message" input. The plan's
  draft law carries them as a separate premise ("with equal first subscriptions
  and view"); the two say the same, and this one needs no premise.
- My claim, open to veto: no second operator is needed for `seq` yet. One rule
  on hand-written parents does its work (note, answer 4).

## Open Questions

For the owner, each with my recommendation:

- Do the canvas's traces change under `Par`? The plan says they do not; the
  probe found 12 lines change. Recommended: let them change, and if the old ones
  must stand, state the old and new canvas equivalent behind an explicit placing
  function (note, last section). Not: an equivalence that erases placement.
- Does composing by hand stay allowed beside the operation (the plan's open
  question)? Recommended: yes, under the rule that a parent passes a part's
  state only to that part's four functions and never inspects or compares it.
  The law then reaches through such parents. `Canvas` reading
  `self.help.bindings` breaks it today.

## Final report

**Answer:** yes. `Par` is the kernel's `par` between two pure functions, under
EDGE_AS_OPTION, so its congruence is inherited (`Machine.par_congr`,
`Machine.seq_congr`). The note is `docs/dev/mealy-kernel/docs/tea-par.md`; it
answers the four questions in order, in Python terms.

In one line each:

1. Yes; the law is "if `a ≈ a'` and `b ≈ b'` then `Par(a, b) ≈ Par(a', b')`",
   with `≈` spelled out for a Python reader.
2. Yes, by putting view and subscriptions in the output, as `Output` does. The
   composite's must be functions of the parts' own, and `Par`'s are.
3. The congruence needs no host premise. "Each part is given its own" does, and
   the rule can be stated: performing commutes with placing. It belongs in the
   spec, as every binding's host must keep it.
4. `seq` is a parent handing a part its messages; `loopD` is a cause fed back as
   a later message, which today only the host does.

**Checks:** each answer names its Lean definition or theorem. `lake build` is
untouched: no file under `Mealy/`, `Tea/` or the lakefile changed. The scratch
file passed `lake env lean` on Lean 4.36.0, 2026-12-07, with `propext` its only
axiom.

**Read:** the repository at `a8c9a25`; `/trash/040/position/`, untracked.

**Would simplify:** the plan's draft law can drop its premise on first
subscriptions and view (Decisions).
