---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-kernel/CLAUDE.md # yours, amended by `python-rationalize` on 2026-12-08: working rules 10 to 13, next steps 5 and 6
  - docs/dev/mealy-kernel/docs/principles.md # new, by the same: what the design's principles decide for the Lean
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

The Python settled on 2026-12-07 (the ledger's PYTHON_SETTLED), and two accounts
of it, written blind, are reconciled into `docs/dev/formalization.md`. `Tea/`
still states the design of 2026-12-04, and `lake test` replays traces that no
longer exist. Rewrite `Tea/` to state the account, in the build, with no
`sorry`. The owner's measure: "formalism is rigorous and simple, implementation
is useful and usable."

It is more than one sitting. Plan it as units of your own, in your own
directory, and run them; this file is the brief for the whole. Record your
plan's path under Decisions, keep Steps current, and send `done` at the end of
each stage below.

1. Now, what does not turn on places. The account's LEAN_OWES: `opt` and `each`
   with their congruences; the tea machine's record with `obs`, `Run` and
   `Changes`; EQUIV's lemma; RUN_CONGR and FILTER moved in from scratch;
   THINNING proved. RUN_TERM is held open (`?+`): prove it, or show where it is
   false.
2. When the coordinator says the Python has landed PAIR_AND_PARALLEL, with
   places as it then has them: `MachinePair` and the row; PAR_TERM, PAR_CONGR
   and VIEW_MAP moved in from scratch; PAR_RUN proved, with the lemma
   ROW_RUN_OWED names.
3. Then the traces. The Python writes them, and the Lean replays every one under
   `spec/*/traces/` exactly: the programs in Lean, the wire, and replay.
   `lake test` passes. Each file of the 2026-12-04 design goes as it is
   replaced, and none stays in the build.

Where the account and the Python at HEAD differ, the Python is the reference,
and the difference is a finding for the coordinator. Where a law of the account
is false in Lean, that is the finding worth most: stop and send it at once.

The owner reads Python fluently and does not read Lean. So each theorem the
account cites has its statement in the spec's words in a note of yours, with its
file, its name and its axioms, and the account's "proved" then cites that.

On the owner's instruction, `python-rationalize` amended your design-process
prose to carry the principles of the Python's design ledger (`056d47b..d7c2e67`,
under a license that has ended): `docs/principles.md`, new; `CLAUDE.md`, working
rules 10 to 13 and next steps 5 and 6; `docs/decisions.md`, O-008, which leaves
to you whether the old `Tea/` is ported or written anew; a head note in
`docs/laws.md`. Reread them before you plan. They are yours again to keep. Tell
the coordinator at once what you cannot work under, and do not work around it.

**Checks:** at the end of each stage, `lake build` and `lake test` pass with no
`sorry`, and the note lists `#print axioms` for each theorem the account cites.

**Scope (only these files):** `docs/dev/mealy-kernel/`, yours; this file's
sections below.

## Steps

Stage 1, in flight. The plan's checkboxes are the record:
`docs/dev/mealy-kernel/tea-port.md`.

- [x] The principles and the amended rules reread. Nothing there that the kernel
      session cannot work under.
- [x] The library of 2026-12-04 removed; `lake build` and `lake test` pass.
- [x] The new library's definitions and stage 1's statements, in the build.
- [ ] Their proofs: six units of sub-agents, in parallel.
- [ ] `docs/tea.md`, each theorem in the spec's words with its axioms.

## Decisions

- The plan is `docs/dev/mealy-kernel/tea-port.md`; its units are handoff files
  in `docs/dev/mealy-kernel/subagents.kb/`, 009 onward.
- `Tea/` is written anew, and the old library was removed whole at the start,
  not file by file as each is replaced (`docs/decisions.md`, D-019, which
  answers O-008). None of its laws is of the settled design, the new library
  keeps the name `Tea`, and its trace check could not pass. So `lake test` runs
  the law tests alone until stage 3.
- `opt` and `each` are in `Mealy/Each.lean`, as functions on the record and not
  constructors of `Term`.
- A subscription's meaning is a class, `Tea.Subscription`: its machine from its
  first state, and its sources. A run keeps, for every subscription, the state
  its machine has reached, and reads it only of those held.

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
