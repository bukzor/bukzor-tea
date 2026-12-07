---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/formalization.kb/CLAUDE.md
  - python/.claude/rationalize.md # only "The owner's rulings, 2026-12-06" and "Vetoable, not waiting": the owner's words, dated
  - python/.claude/rationalize.kb/CLAUDE.md # the owner's standard for the Python, verbatim
  - python/.claude/postbox/from/python-formalized-for-tea/034-four-statements-of-the-owner.md
  - docs/dev/claims.kb/generalized-mvc.md # only its head note and its `!` claims (`grep -nE '[A-Z_]!'`): the rest states the design of 2026-12-04
  - spec/ # all of it, the traces included
  - docs/dev/mealy-kernel/Mealy/ # the kernel: Machine.lean, Equiv.lean, MachineLaws.lean first
---

# The design formalized from its intent: what must hold

**Parent:** [the bridge plan][plan]

## Problem Statement

The owner reshaped the design in the Python over three days, and it settled on
2026-12-07 at `22d1c79`. `/spec/` was rewritten to state it. The Lean, the
ledger and the TypeScript are rewritten next, and the first step is a formal
account of the design. The owner's measure of the result: "formalism is
rigorous and simple, implementation is useful and usable."

Two agents write that account at once, from different evidence, and neither
sees the other's. A third reconciles them. The owner's reason: "to avoid
self-agreement, give them two usefully-differing roles, such that agreement is
more likely to be due to truth than bias". You are the one who reads the
intent. State what must hold of any implementation, as mathematics over the
kernel's `Machine`: the things there are, the operations on them, and what
holds of those operations, so that a reader could write it in Lean beside
`Mealy/`.

**Your evidence is the owner's words, `/spec/` and the kernel's `Mealy/`, as
the required reading names them, and nothing else.** Open nothing else under
`/python/`: no `.py` file, no test, no handoff file. Open nothing under
`docs/dev/mealy-kernel/` but `Mealy/`: its `Tea/` states the design of
2026-12-04, and its `docs/` are notes written from the code. Open nothing
under `/trash/` (but `trash/bridge-019/`, your own), `/measure/`, `/layering/`,
`/typescript/` or `/spikes/`, no other handoff file, and no git history. The
other agent works from the code, and your account is worth having because it
owes nothing to it. The spec cites code, tests and notes for what it says is
tested or proved: record what it says and that you did not open them.

Your role errs by stating an intent the code does not meet, or one the spec
states beyond what the owner asked. So say of each claim who says so:

- the owner, quoted, with the date and the file and line;
- the spec, by line;
- the kernel, by file and the name of the definition or theorem;
- you, inferring from those, naming them.

Where the spec and a ruling of the owner's differ, follow the ruling and
record the difference as a finding.

State:

1. Each thing the spec defines as a set or a type, and each operation as a
   function with its signature. For each, say which of the kernel's operations
   it is (a pure function, `par`, `seq`, `loopD`, a machine's `run`), with the
   theorem it inherits, or that it is none of them and what it would take.
2. Every law the spec states or the owner asked for, in full, with its
   premises and its standing by the spec's own account: proved, tested, owed,
   or a premise nothing checks. Then the laws a rigorous account needs that
   the spec does not state.
3. What is undetermined: where two bindings that both conform could differ in
   what a program or a trace observes.
4. What is not simple: each statement the spec makes by cases, conditions or
   exceptions. For each, the simpler statement there would be, and what it
   would cost. The owner's "simple" is judged by this list.
5. Each difference between the spec and the owner's words.

Load `Skill(formalize)` for the posture and its bar, and `Skill(llm-claims)`
for the notation. Deliver one claim ledger, nested by theory, each claim
citing its source as above. Write the mathematics in plain text
(`step : S × Event → S × [Output]`), not in Lean and not in Python. At most
300 lines.

**Checks:** every claim cites its source. Every kernel name you cite exists
(`grep -n` it). `lake build` is untouched, since you change nothing under
`docs/dev/mealy-kernel/`. Scratch, if any, is under `trash/bridge-019/`. (`trash/019/` is another
plan's, from 2026-12-06, and holds old code: it is not yours to open.)

**Scope (only these files):** `docs/dev/formalization.kb/from-the-intent.md`;
`trash/bridge-019/**` (untracked); this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
