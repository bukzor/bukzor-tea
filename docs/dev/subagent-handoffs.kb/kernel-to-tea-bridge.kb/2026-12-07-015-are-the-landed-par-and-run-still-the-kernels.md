---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-kernel/docs/tea-par.md # your answer to 014, which the Python now builds on
  - python/tea/par.py # `Par`, `First`, `Second`, `InPlace`, as landed
  - python/tea/run.py # `Run`, `begin`
  - python/tea/changes.py # `Changes`
  - python/tea/host.py # `Performer`, `Performs`, `Anywhere`: where the placing rule now lives
  - spec/README.md # composition and its law; the pump, the run
  - python/.claude/rationalize.kb/2026-12-07-044-par.md # Decisions and Final report: what differs from your sketch
  - python/.claude/rationalize.kb/2026-12-07-043-the-pump-cut-along-purity.md # Final report
  - python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md # the item on `Run` and `Changes`
---

# Are `Par` and `Run`, as landed, still the kernel's?

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. Read and answer, as in 014: nothing is added to the
library, and the order stands (the ledger's PYTHON_REFERENCE). A scratch Lean
check is welcome. It made your last answer worth more than an asserted one.

Since that answer two designs have landed in `/python/` and `/spec/`, at
`fce78ca`. Each rests on a law your note states or implies, and each differs
from what you read.

1. **`Par`** (unit 044). Two differences from `tea-par.md`, by that unit's
   record. A placed subscription hands an event in no place to its machine as
   itself, not as none, so `Second(Tick)` reaches both parts of an inner
   `Par`. And the placing rule is each performer's, not the host's: a
   `Performer[C]` performs `Anywhere[C]`, and gives what follows in the
   cause's place. The unit says: "still a pure route, so the law holds." Does
   it? Does the congruence hold exactly as the spec states it? Is "performing
   commutes with placing" still the premise for "each part is given its own",
   now that it is stated of each performer?
2. **`Run` and `Changes`** (unit 043). The Python's session claims `Run(p)`
   is your delayed feedback, `loopD`, and no static `par`, because the set of
   machines changes; and that "if a ≈ a' then Run(a) ≈ Run(a')" holds with
   your `≈`, unproven. Is `Run` a `loopD` of something you can name? Does that
   congruence hold? In one sentence: is there a law relating the run of a
   `Par` to its parts worth stating now?

Where an answer is no, say the least change to the Python that makes it yes.

A cold review of the same two units runs beside you, in the Python's plan
(its unit 045). It tries to break the congruence from the Python's side. The
owner, 2026-12-07: "to avoid self-agreement, give them two usefully-differing
roles, such that agreement is more likely to be due to truth than bias". So
do not read that unit's file until you have reported; it is kept from yours.

**Checks:** each answer names the Lean definition or theorem it rests on, by
file and name; no file under `Mealy/`, `Tea/` or the lakefile changes.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/`, and this
file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
