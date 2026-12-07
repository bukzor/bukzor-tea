---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/formalization.kb/CLAUDE.md
  - python/README.md
  - python/ # every .py file at HEAD, tests included; nothing under python/.claude/
---

# The Python formalized from its code alone: what the program does

**Parent:** [the bridge plan][plan]

## Problem Statement

The owner reshaped the design in the Python over three days, and it settled on
2026-12-07 at `22d1c79`. The Lean, the ledger and the TypeScript are rewritten
from it next, and the first step is a formal account of it. The owner's measure
of the result: "formalism is rigorous and simple, implementation is useful and
usable."

Two agents write that account at once, from different evidence, and neither
sees the other's. A third reconciles them. The owner's reason: "to avoid
self-agreement, give them two usefully-differing roles, such that agreement is
more likely to be due to truth than bias". You are the one who reads the code.
State what the Python does, as mathematics: the things there are, the
operations on them, and what holds of those operations, so that a reader could
write it in Lean without opening the Python.

**Your evidence is the code and its tests at HEAD, and nothing else.** Open
nothing under `/spec/`, `/docs/` (but the two files named above),
`/python/.claude/`, `/trash/` (but your own directory), `/measure/`,
`/layering/`, `/typescript/` or `/spikes/`, and no git history. The other agent
works from the intent, and your account is worth having because it owes
nothing to it. A docstring, a comment or the README says what its author
meant. Where the code does otherwise, the code is your evidence and the
difference is a finding.

Your role errs by taking an accident of the code for design. So say of each
claim what holds it in place:

- a type the checker checks;
- an assertion or a refusal at run time;
- a test, by name;
- nothing: one implementation does it, and another that passed every test
  could do otherwise.

Cover everything `python/tea/` defines, and what `ask.py`, `canvas.py` and
`traces.py` use of it. In the code's own names: events and sources; `Machine`
and a mealy machine; subscriptions and their machines; the loop's step; `Run`;
`Changes`; the pump; the host and its performers; `Par` and places; monitors,
records, the wire and replay.

State:

1. Each thing as a set or a type, and each operation as a function with its
   signature. Prefer a plain function to an object with state. Where a thing
   is a known structure (a product, a fold, a homomorphism, a writer), say
   which, and check that its laws hold here before you name it.
2. Every law relating two operations: equivalence and what preserves it, what
   composes, what erases, what commutes, what a run of a whole is in terms of
   the runs of its parts. Look for laws the tests do not state. Try each on
   the code, by a script under `trash/018/` where no test does, and say what
   you ran.
3. What the code leaves its caller to keep: each premise nothing checks, and
   what goes wrong when it is broken, shown by a script where that is cheap.
4. What is undetermined: behaviour a caller can observe that no type,
   assertion or test fixes.
5. What does not fit: a piece you could state only by cases, or that you
   would cut. The owner's "simple" is judged by this list.

Load `Skill(formalize)` for the posture and its bar, and `Skill(llm-claims)`
for the notation. Deliver one claim ledger, nested by theory, each claim
citing `file:line` or a test's name. Write the mathematics in plain text
(`step : S × Event → S × [Output]`), not in Lean and not in Python. At most
300 lines.

**Checks:** from `python/`, `uv run basedpyright && uv run pytest -q` pass as
you found them, since you change nothing there. Every claim cites its
evidence. Each script you ran is under `trash/018/` and named where its result
is used.

**Scope (only these files):** `docs/dev/formalization.kb/from-the-code.md`;
`trash/018/**` (untracked); this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
