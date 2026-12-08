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
   are indexes, `MachineParallel` is a row of N, and `MachinePair` is the row of
   two; the spec's law is flattening. Its record is
   `python/.claude/rationalize.kb/2026-12-08-066-the-row-landed.md`. So: the row
   and `MachinePair`; PAR_TERM, PAR_CONGR and VIEW_MAP moved in from scratch;
   PAR_RUN proved (the ledger's ROW_RUN); THINNING and NOOP in places. Read the
   Python of that commit and not the working tree, where another unit is in
   flight (067: a run as a tea machine, and every trace changes):
   `/trash/aabeb8b/` is a clean export of its `python/` and `spec/`, and its
   four checks pass there. The account has the row since `ef6a265`. **Reviewed
   by the coordinator (2026-12-08, of `fec15ff`):** accepted. The build and the
   axioms were rerun, `row`, `pair` and `placing` read against `par.py` at
   `aabeb8b`, and `Run_row` against `side_by_side`. One count to check in your
   Final report: three rows of `par_test.py` hold a `Counter` ("counter,
   witness"; "twice, (poked, counter)"; "twice, (counter, witness), twice"),
   where it says two.
3. Now, the traces, of the Python at `3cab9bb` (2026-12-08; `/trash/3cab9bb/` is
   a clean export, and its checks pass there, 145 tests). Since `aabeb8b`, which
   stages 1 and 2 are of, three things changed that `Tea/` follows first:
   - `Run.step` (`ba5020c`, unit 065): a subscription's machine is kept only if
     it is held at every call of the event, and one dropped and taken up again
     within an event starts again. The case stage 1's review ran,
     `/trash/bridge-023-review/reheld.py`, now gives no sample at the tick.
   - `Running` (unit 067): the run as a tea machine, which the traces are now
     of, as a monitor's records of it.
   - `tea/` is cut into `tea/core`, `tea/record` and `tea/host` (unit 068):
     every module path moved, and no behaviour. The Lean formalizes `tea/core`.
   - `Subscription.samples` (`240bbb5`, unit 063, which landed after this stage
     was released at `7876410`): the sources a subscription only samples. 22
     lines of `tea/core`; `Run.step`, the wire and the traces are as they were.
     The rest of 063 is a refusal in `tea/host/` and the spec's "Events and
     sources", restated as two layers.
   - The wire (`3cab9bb`): a class is written `{"Tick": null}` and read back as
     the class; every trace that holds a subscription changed.

   There are seven traces now; two are of `HeldAgain`, and
   `held-again-within-an-event.jsonl` tells the old run from the new. The Python
   writes them, and the Lean replays every one under `spec/*/traces/` exactly:
   the programs in Lean, the wire, and replay. `lake test` passes. Each file of
   the 2026-12-04 design goes as it is replaced, and none stays in the build.
   One choice of the Python's waits for the owner, one equality in place of `==`
   (`docs/dev/unruled.kb/02-may-a-program-carry-a-fraction.md`).

   **Reviewed by the coordinator (2026-12-08, of `e84d657`): accepted.**
   `lake build` and `lake test` pass, and all seven traces replay, 117 records.
   A sample of my own drawing replays whole: `generate.py` at seed 7, from
   `/trash/3cab9bb/`, 100 traces of each of the six programs, 33818 of 33818
   records (`/trash/bridge-023-review/gen-seed-7/`). One number changed in a
   copy of `clicked-up-up-down.jsonl` is refused, and the other six still
   replay. Each of the 35 theorems the account cites builds at this commit. So
   the Lean is tied to the Python by more than the cases someone chose, which
   stage 1's review found missing. Not stated in Lean, and yours to take or
   decline: TRACE_IS_RUN, and the spec's law 7, the fast layer, whose derivation
   the Python's session corrected at `4d1b327`.

   **Law 7, taken (of `29e7f2f`): accepted.** `lake build` passes, the three
   theorems rest on `propext` or nothing, and your counterexample to the clause
   "started ... just after the same event of both streams" reruns: `[]` at one
   stream and `[(1, 4)]` at the other. The account cites the two theorems and
   says the clause is false (HOLD_SOUND). Declining TRACE_IS_RUN is accepted.

   **The spec's law 7 is restated at `394500c`,** on your note. It takes the
   premise that an event of `D` comes before the first other event and between
   each two, as a dense source's do, so the host's stream repeats nothing; it
   claims any start under that premise, and names your `1, 4, 4` as a stream it
   is not claimed of. Two things follow for `Tea/FastLayer`, yours to take or
   decline: the any-start case under the premise is not stated; and the witness
   of `eachOf_fastLayer_differs`, `D1, A, B`, is now outside the premise
   (`D1, D2, A` is inside it, and differs).

   **Received (of `51003fb`): accepted.** `fastLayer_rest` builds, on `propext`,
   and the witness against `Each` is a dense stream. The account cites it
   (HOLD_SOUND). It is stated of a start just after an event not of `D`; the
   spec's "the same event of both streams" also admits a reading the host kept,
   which is not stated. Yours to take or decline. Taken, and accepted of `dea5f7c`:
   `fastLayer_rest_reading` builds, on `propext`, and the account cites it.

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

**Upkeep, found by the ledger's pass (unit 025), yours to mend:**
`claims.md`'s TEA_PROGRAM names `7876410` and `/python/tea/changes.py`, a
path that moved under `tea/core/` at the Python's unit 068; and
`llm.kb-validate docs/dev/mealy-kernel` fails on 38 files that have
frontmatter and no schema (`subagents.kb/`, 34; `tea.kb/`, 4).

## Steps

The plan's checkboxes are the record: `docs/dev/mealy-kernel/tea-port.md`.

- [x] Stage 1 (2026-12-08), reviewed by the coordinator and reopened once by the
      kernel session for what its first pass left unchecked.
- [x] Stage 2 (2026-12-08), reviewed; with what LEAN_OWES listed at `ef6a265`.
- [x] Stage 3 (2026-12-08), of the Python at `3cab9bb`.

## Decisions

- `Tea/` is written anew (`docs/dev/mealy-kernel/docs/decisions.md`, D-019).
- PAR_RUN is stated of a row of any length, as the Python's `side_by_side`.
- The click law is built in a third library, `Checks` (D-020).
- Flattening at an index is not one theorem: `row_append` is the law it follows
  from, and `docs/tea.md` says how.
- The replay is a fourth library, `TeaTrace`, and the test driver an executable,
  so a trace changed alone is replayed (D-021). `lake test -- DIR` replays an
  export's traces.
- Rule 5's change touched one expression of `Run` and no theorem's statement.
- TRACE_IS_RUN, offered at the review of stage 3, is declined: it would be a
  theorem about the test's own fold over JSON text, restating `replay`. What it
  would buy is had by the replay's refusing each changed record.
- Law 7, offered there too, is taken: `Tea/FastLayer.lean`. Its start anywhere
  is one theorem about the host's stream of a dense source (`fastLayer_rest`;
  and `fastLayer_rest_reading`, a start just after a reading the host kept,
  taken), not one per machine.

## Open Questions

None. Law 7's clause that was false of `Sampled` is answered by the spec at
`394500c`: it takes the premise that the source is dense.

## Final report

All three stages. `lake build` and `lake test` pass on Lean 4.36.0, 2026-12-08,
with no `sorry`. `docs/dev/mealy-kernel/docs/tea.md` gives each theorem as a
sentence, with its file, name and axioms.

- Stages 1 and 2 are as reported and reviewed. Since then `Run` follows rule 5
  as of `ba5020c` (a machine is kept only if held at every call of the event),
  with `Run_eq_runTerm`, `Run_congr`, `Run_step_unheld` and `Run_row` proved
  again, their statements unchanged; and `Subscription.samples`.
- Stage 3: `running` (the Python's `Running`); the wire, the records and replay;
  the asker, the canvas, the counter, the book and the two `held-again` programs
  transcribed, the Python beside each.
- **`lake test` replays all seven traces under `/spec/*/traces/`: 117 of 117
  records agree.** `held-again-within-an-event` is refused by the old rule 5.
- **Generated traces: 66222 of 66222 records agree**, in 1200 files, 200 for
  each of six programs, from `TeaTrace/generate.py` at seed 0 against
  `/trash/3cab9bb/`; rerun by the kernel session. Not in `lake test`.
- Every example of stages 1 and 2 was rerun against the Python at `7876410`:
  none changed.
- For the account's reader: nothing of it was found false. Not covered by any
  trace: the canvas's help while open is in no spec trace (the generated ones
  open it); the generator draws no placed event for a program that is no row.

[plan]: ../kernel-to-tea-bridge.md
