---
managed-by: Skill(llm-subtask)
status: done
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
   itself, not as none, so `Second(Tick)` reaches both parts of an inner `Par`.
   And the placing rule is each performer's, not the host's: a `Performer[C]`
   performs `Anywhere[C]`, and gives what follows in the cause's place. The unit
   says: "still a pure route, so the law holds." Does it? Does the congruence
   hold exactly as the spec states it? Is "performing commutes with placing"
   still the premise for "each part is given its own", now that it is stated of
   each performer?
2. **`Run` and `Changes`** (unit 043). The Python's session claims `Run(p)` is
   your delayed feedback, `loopD`, and no static `par`, because the set of
   machines changes; and that "if a ≈ a' then Run(a) ≈ Run(a')" holds with your
   `≈`, unproven. Is `Run` a `loopD` of something you can name? Does that
   congruence hold? In one sentence: is there a law relating the run of a `Par`
   to its parts worth stating now?

Where an answer is no, say the least change to the Python that makes it yes.

A cold review of the same two units runs beside you, in the Python's plan (its
unit 045). It tries to break the congruence from the Python's side. The owner,
2026-12-07: "to avoid self-agreement, give them two usefully-differing roles,
such that agreement is more likely to be due to truth than bias". So do not read
that unit's file until you have reported; it is kept from yours.

**Checks:** each answer names the Lean definition or theorem it rests on, by
file and name; no file under `Mealy/`, `Tea/` or the lakefile changes.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/`, and this
file's sections below.

## Steps

- [x] read; answers worked out; two checks run by sub-agents and rerun; the note
      written

## Decisions

- The two checks went to sub-agents of lesser models, by the owner's word to
  this session on 2026-12-07 ("define subtasks that don't benefit from frontier
  tokens"). I wrote each statement to be checked and reran each result.
- The checks are kept as files beside the note, not in `/trash/`, so the
  Python's session can lift the test.
- My claim, open to veto: `Run`'s congruence is stated for any way of writing
  rules 2 and 5, so the spec may rewrite them without reopening it.
- Unit 045's file is unread, as asked.

## Open Questions

For the owner, with my recommendation:

- A parent written by hand that holds a `Par` and causes events itself has its
  results handed to every part beneath it that holds their class (tested).
  Recommended: a rule beside the one already in the spec for such parents: it
  causes nothing in no place, and puts what causes in a part of its own, as
  `Par(own, Par(a, b))`. The other remedy keeps the code and weakens the
  sentence to what is true: a part is given what follows its own causes and
  those of a parent that holds it by hand. The canvas causes nothing, so neither
  costs anything today.

## Final report

**Answer:** `docs/dev/mealy-kernel/docs/tea-run.md`. Read at `fce78ca`.

1. `Par`. The congruence holds exactly as the spec states it
   (`Machine.par_congr`, `Machine.seq_congr`); the change to `InPlace` does not
   touch it. "Still a pure route" is right, of the placed subscription's own
   congruence. Commuting is still the premise of "each part is given its own";
   it holds by construction for `Performer`, and is an unchecked obligation on a
   `Performs` written by hand. One gap, above.
2. `Run`. "If a ≈ a' then Run(a) ≈ Run(a')" holds and is proved in scratch
   (`runOf_congr`; `Machine.bisim_iff_traceEq`, `Machine.Bisim.sound`), by a
   direct argument. At one tick per event `Run` is not a `loopD` around the
   program, which is stepped once per message; at one tick per call it is, with
   the machines and the unhanded messages in the register (by hand, unchecked).
   The law worth stating: the run of `Par(a, b)` is its parts' runs side by
   side, each on its share of the events, outputs merged. Tested on 4000 event
   lists, not proved.

**Least changes:** say in the spec that `≈` compares sequences as sequences
(`()` and `[]` differ in Python); say at `Performs` that it must commute; the
rule or the sentence of the Open Question.

**Checks:** `docs/tea-run.RunCheck.lean`, Lean 4.36.0, no error, axiom `propext`
only; `docs/tea-run.par_run_test.py`, 5 pass in a copy of `/python/` at
`469a490`. No file under `Mealy/`, `Tea/` or the lakefile changed; `lake build`
passes. `tea-par.md`'s sentence on `InPlace` is corrected.

[plan]: ../kernel-to-tea-bridge.md
