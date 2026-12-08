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
2. Now: the Python landed PAIR_AND_PARALLEL at `aabeb8b` (2026-12-08). Places
   are indexes, `MachineParallel` is a row of N, and `MachinePair` is the row
   of two; the spec's law is flattening. Its record is
   `python/.claude/rationalize.kb/2026-12-08-066-the-row-landed.md`. So: the
   row and `MachinePair`; PAR_TERM, PAR_CONGR and VIEW_MAP moved in from
   scratch; PAR_RUN proved, with the lemma ROW_RUN_OWED names; THINNING and
   NOOP in places. Read the Python of that commit and not the working tree,
   where another unit is in flight (067: a run as a tea machine, and every
   trace changes): `/trash/aabeb8b/` is a clean export of its `python/` and
   `spec/`, and its four checks pass there. The account still says `Par`; it
   is being restated for the row now, so take its labels for your note when
   it lands, and say where your statements differ from it.
3. Then the traces, once the coordinator names the commit they settle at. The
   Python writes them, and the Lean replays every one under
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

**Stage 1, reviewed by the coordinator (2026-12-08, of `3fa0cc7`):** accepted.
The build and the axioms were rerun, `Run` read against `python/tea/run.py` line
by line, and the examples compared with `run_test.py`; all hold. Your two
questions: yes, the two scratch files may go, since the account cites the build
since `9a6ab4e`; and no theorem of what is performed is wanted. Four things the
review found, each yours to take or decline, with the reason in Decisions.
Scratch for each is `/trash/bridge-023-review/`.

1. Only reading and ten cases tie `Run` to the Python's. One more case, a
   subscription dropped and taken up again within one event, agrees in both
   (`reheld.py`, `Probe.lean`); the account says no test has it. At stage 3,
   once the Lean replays a trace, have it replay generated ones too, and say how
   many: that is the check that every theorem here is about the Python.
2. `Run_congr` is proved twice. It follows in three lines from `Run_eq_runTerm`
   and `runTerm_congr` (`Probe.lean`, `Run_congr_short`), so `turn_rel`,
   `foldl_turn_rel` and `exists_rel_of_equiv` can go.
3. `Run_step_unheld`'s premise is discharged of no subscription. Of the
   examples' `Each` and `Sampled` it takes ten lines (`Probe.lean`,
   `noop_examples`). Of the library's own, with `InPlace` at stage 2, it would
   close the account's "by hand" on NOOP.
4. None. The coordinator read two stubs in `Mealy/Opt.lean` as `sorry` in the
   build; they are text inside a comment (lines 165 to 169), as you answered.

**Checks:** at the end of each stage, `lake build` and `lake test` pass with no
`sorry`, and the note lists `#print axioms` for each theorem the account cites.

**Scope (only these files):** `docs/dev/mealy-kernel/`, yours; this file's
sections below.

## Steps

The plan's checkboxes are the record: `docs/dev/mealy-kernel/tea-port.md`.

- [x] Stage 1 (2026-12-08), reviewed by the coordinator and reopened once by the
      kernel session for what its first pass left unchecked.
- [ ] Stage 2, on the coordinator's word.
- [ ] Stage 3.

## Decisions

- The plan is `docs/dev/mealy-kernel/tea-port.md`; its units are handoff files
  in `docs/dev/mealy-kernel/subagents.kb/`, 009 onward.
- `Tea/` is written anew, and the old library was removed whole at the start,
  not file by file as each is replaced (`docs/decisions.md`, D-019, which
  answers O-008). None of its laws is of the settled design, the new library
  keeps the name `Tea`, and its trace check could not pass. So `lake test` runs
  the law tests alone until stage 3.
- What the Lean does otherwise than the Python, on purpose:
  `docs/dev/mealy-kernel/docs/tea.md`, its first section.
- The review's four findings (2026-12-08):
  1. Taken, for stage 3: generated traces replayed beside the spec's, with their
     number. `docs/dev/mealy-kernel/tea-port.md` holds it.
  2. Taken: `Run_congr` is three lines from `Run_eq_runTerm` and
     `runTerm_congr`; the direct proof and its three lemmas are gone.
  3. Taken: `eachOf_noop`, `sampled_noop`, `builtin_noop`, and
     `Run_step_unheld_builtin`, with no `noop` left. `InPlace`'s is stage 2's.
  4. Declined: the two stubs are text inside a comment of `Mealy/Opt.lean`, not
     declarations. `lake build` compiles neither and warns of no `sorry`.
- The two scratch files are removed; the notes that cited them cite the build.

## Open Questions

None open. The coordinator answered both of stage 1's.

## Final report

Stage 1, as it stands after the coordinator's review and the kernel session's
own. `lake build` and `lake test` pass on Lean 4.36.0, 2026-12-08, with no
`sorry`; `docs/dev/mealy-kernel/docs/tea.md` gives each theorem as a sentence,
with its file, name and axioms (at most `propext`, `Quot.sound`).

- Proved: `opt` and `each` with their congruences; EQUIV; RUN_TERM, and from it
  RUN_CONGR; FILTER, and at a run; NOOP of `Each` and `Sampled`; THINNING for a
  `Sampled` in no place, by a rule one event at a time and in the spec's wording
  (`thins_of_keepsLatest`).
- **RUN_TERM holds as the account writes it**: its `?+` can close.
- Checked against the Python, expected values printed by scripts from it: every
  output of `Run`, whole, for the eight programs `run_test.py` pins; `changes`
  and `effects` on eleven cases.
- Nothing of the account was found false. For its reader:
  - NOOP is no longer "by hand" for `Each` and `Sampled`. It stays a hypothesis
    of an author's own subscription, unchecked in the Python.
  - THINNING's two wordings are tied by a theorem. `KeepsLatest` asks a little
    more than is needed at an event of both `D` and `X`, as the spec's sentence
    does.
  - FAITHFUL_EQ and PURE are not hypotheses: Lean has them by construction.

[plan]: ../kernel-to-tea-bridge.md
