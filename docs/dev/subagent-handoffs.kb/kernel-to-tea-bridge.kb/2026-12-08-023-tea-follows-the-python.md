---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/formalization.md # whole; LEAN_OWES last, and each law's standing
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md # "Success criteria", as restated on 2026-12-07
  - python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md # the Python's session's list of what changed, and what each touches in `Tea/`
  - python/.claude/postbox/from/lean-vs-python/000-what-the-lean-needs-told.md # `Tea/` read beside the Python on 2026-12-06; its claims are unverified
  - docs/dev/claims.kb/generalized-mvc.md # PYTHON_SETTLED, PAIR_AND_PARALLEL, PLACES_AS_INDEXES, ROW_IS_TREE, VIEWS_PLACED
---

# `Tea/` follows the Python: the formal account, in Lean

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. This is the port that your row of the licenses table
says waits for a brief.

The Python settled on 2026-12-07 (the ledger's PYTHON_SETTLED), and two
accounts of it, written blind, are reconciled into `docs/dev/formalization.md`.
`Tea/` still states the design of 2026-12-04, and `lake test` replays traces
that no longer exist. Rewrite `Tea/` to state the account, in the build, with
no `sorry`. The owner's measure: "formalism is rigorous and simple,
implementation is useful and usable."

It is more than one sitting. Plan it as units of your own, in your own
directory, and run them; this file is the brief for the whole. Record your
plan's path under Decisions, keep Steps current, and send `done` at the end
of each stage below.

1. Now, what does not turn on places. The account's LEAN_OWES: `opt` and
   `each` with their congruences; the tea machine's record with `obs`, `Run`
   and `Changes`; EQUIV's lemma; RUN_CONGR and FILTER moved in from scratch;
   THINNING proved. RUN_TERM is held open (`?+`): prove it, or show where it
   is false.
2. When the coordinator says the Python has landed PAIR_AND_PARALLEL, with
   places as it then has them: `MachinePair` and the row; PAR_TERM, PAR_CONGR
   and VIEW_MAP moved in from scratch; PAR_RUN proved, with the lemma
   ROW_RUN_OWED names.
3. Then the traces. The Python writes them, and the Lean replays every one
   under `spec/*/traces/` exactly: the programs in Lean, the wire, and replay.
   `lake test` passes. Each file of the 2026-12-04 design goes as it is
   replaced, and none stays in the build.

Where the account and the Python at HEAD differ, the Python is the reference,
and the difference is a finding for the coordinator. Where a law of the
account is false in Lean, that is the finding worth most: stop and send it at
once.

The owner reads Python fluently and does not read Lean. So each theorem the
account cites has its statement in the spec's words in a note of yours, with
its file, its name and its axioms, and the account's "proved" then cites that.

While `python-rationalize` holds its license on your design-process prose
(the root `CLAUDE.md`), change none of those files. Keep what you would write
to "Current state" and "Next steps" until the coordinator says it has ended.

**Checks:** at the end of each stage, `lake build` and `lake test` pass with
no `sorry`, and the note lists `#print axioms` for each theorem the account
cites.

**Scope (only these files):** `docs/dev/mealy-kernel/`, yours, less the files
that license names; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
