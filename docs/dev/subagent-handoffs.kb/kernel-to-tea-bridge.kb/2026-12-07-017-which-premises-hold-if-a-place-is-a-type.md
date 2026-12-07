---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-07-048-an-event-is-a-value.md # Decisions and Final report: each sentence about a law, old beside new
  - spec/README.md # composition; every "nothing checks"
  - python/tea/par.py
  - python/tea/host.py
  - python/tea/machine.py
  - python/canvas.py # what an author writes today, with `Par`
  - python/ask.py
  - docs/dev/mealy-kernel/docs/tea-thinning.md # yours, with tea-par.md and tea-run.md
---

# Which of composition's premises would hold by construction if a place were a type?

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. A question of design this time, asked of you because
you hold both sides. Read and answer; nothing is built in `/python/`.

`Par` landed this morning. Three rounds since (your 015 and 016, the Python's
units 045 to 048) have mended sentences about it. The laws are now true as
stated, and what they rest on has grown. `spec/README.md` says "nothing
checks" of three things. It states one more premise (a parent must not tell
apart what `==` holds equal), one condition ("where no parent above it causes
events of its own"), and one exception (a source is never a place class). The
owner's measure of `python/tea` rose from 252 to 318 on the day (`/measure/`).
The owner's criterion, 2026-12-07: "formalism is rigorous and simple,
implementation is useful and usable."

Every one of those faults was about placement: an event wrapped in `First` or
`Second` at run time, in one universe of events told apart by `isinstance`.
Your `par` has none of these premises. Its input is a product, and a place
is a type.

1. Unit 048 as landed (`855c607`, `d3a7dd0`, `cfba077`): is anything false as
   now written? It differs from your note in two places. Of the world's
   performer only its readings must be in no place, so an arena may give a
   placed event to address a part. And "a source is never a place class" is a
   sentence, with no check.
2. List what composition now rests on that nothing checks. Of each, say
   whether the kernel has it by construction, and what in the Python makes it
   a premise.
3. Is there a form of `Par`, and of events, in the Python in which most of
   them hold by construction or by the type checker? Give the least such
   form: its signatures in Python, and what the authors of `canvas.py` and
   `ask.py` would write. Say what it costs: what gets harder to write, and
   what Python's checkers cannot state.
4. If there is none, say so, and say which premises are the price of
   composing in Python at all.

Answer at the level of shape. A sketch that type-checks in a scratch copy is
welcome. Your bias is toward the kernel's forms, so the Python's session will
judge what you propose by whether an author would rather write it.

**Checks:** each claim that something holds by construction names the Lean
definition or theorem, or the scratch file, it rests on; no file under
`Mealy/`, `Tea/`, the lakefile or `/python/` changes.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/`, and this
file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
