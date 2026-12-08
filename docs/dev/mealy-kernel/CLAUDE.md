# CLAUDE.md

Orientation for anyone, human or agent, working in this repository.

## What this project is

A small kernel for building and optimizing finite-state machines with outputs
(Mealy machines), written in Lean 4.

- A machine is a plain record over arbitrary types: a state type, an initial
  state, and a one-tick step function. Trace equivalence, composition and the
  rewrite laws are stated on it.
- A term is syntax for a machine over finite types, built from four combinators.
  Every term denotes a machine, and what needs finiteness (the equivalence
  checker, the normal form, the optimizer passes) works on terms.
- Rewrite laws are stated as theorems, tested with random inputs, and then
  proved.
- The long-term aim is an optimizer in which every pass carries a soundness
  proof.

> [!@bukzor] 2026-12-02, sensatim: the goal is to _enable_ efficient compilation
> in general, through general facility in reasoning about machines.
> Compile-to-hardware is the extreme case of that goal, not the goal. Do not
> overfit the system to it.

The project deliberately has one focus: Lean 4 plus property-based testing.
Other tools are deferred (see `docs/tooling.md`).

## Current state (2026-12-07)

If the list below no longer matches the repository, update this section first.

- `Mealy.lean`, `Mealy/*.lean`
  - What: the kernel as a Lake library, one module per layer, with the running
    example from `docs/background.md` as `Term.twoOnes` in `Mealy/Example.lean`.
  - Status: `lake build` passes on Lean 4.36.0 (pinned in `lean-toolchain`). It
    prints the example's trace, `0 0 1 0 0 1 1`, for the machine and for its
    normal form, and checks both by `decide`. The laws and the congruence lemmas
    are proved on the record (`Mealy/Machine.lean`, `Mealy/MachineLaws.lean`),
    and the term-level ones follow from them. `normalize_correct`, `fuseArr` and
    `decEq_correct` are proved. The passes `dropDeadReg` and `minimize` are
    sound by a `decEq` check on their result, not by a proof of the rewrite.
    `Mealy/Timing.lean` defines equivalence up to a delay. `Mealy/Export.lean`
    prints a trace as JSON, in a provisional encoding. Nothing in the build is
    `sorry`; the netlist exporters are a comment.
- `Tea.lean`, `Tea/*.lean`
  - What: a second library, for the repository's TEA spec (`/spec/README.md`): a
    ports machine, a TEA program and the loop over host types, each a function
    into `Machine`, with the spec's two examples. `docs/tea.md` maps each
    definition to its paragraph of the spec. `tea.md` is the plan.
  - Status: built by `lake build`. Both of the spec's hand-written tables are
    reproduced through the loop by `decide`, state columns included.
    `Tea/LoopLaws.lean` proves the loop's invariants, and that it is a `loopD`
    around the program's machine, so equivalent programs have equivalent loops.
    `Tea/Data.lean` and `Tea/Wire.lean` put a typed program on the spec's wire,
    and the executable `TeaTrace` replays trace files and generates the ones
    under `/spec/*/traces/` from the loop.
- `MealyTest.lean`
  - What: the test library: Plausible generators and one `checkLaw` per law.
  - Status: `lake test` fails (run 2026-12-07, Lean 4.36.0). The law tests pass:
    each of the 19 laws agrees on 200 random cases of 4 inputs each. `checkLaw`
    seeds the generator with 0 before drawing, and seeded `Gen.run` draws repeat
    across processes (checked 2026-12-07, Lean 4.36.0), so a failing law
    reproduces on rerun. The trace check fails: `/spec/` and its traces were
    rewritten to follow `python/` (commits `a577375..2f2aaa3`), so the eight
    files `TeaTrace` generates are gone and the three there now are in a format
    it does not read. The `Tea` library still formalizes the spec as it stood
    before `a577375`. The spec is still moving
    (`/python/.claude/postbox/from/python-rationalize/000-spec-and-traces-changed-under-you.md`);
    following it waits for a brief.

## Where to look

- `claims.md`: what the kernel offers its consumers, as a claim ledger. Other
  work cites its labels instead of restating them, so update it in the same
  commit as any change it describes. ([!DRAFT] seeded 2026-12-02 by the
  generalized-MVC session, vetoable.)
- `docs/decisions.md`: why it is designed this way; what is settled and what is
  open.
- `docs/background.md`: what a Mealy machine is, and the theory the kernel rests
  on.
- `docs/laws.md`: which laws exist, and which are tested or proved.
- `docs/tooling.md`: which external tools matter, and which were ruled out.
- `docs/project-factorization.md`: how the code is split into files and
  libraries, and why.
- `docs/tea.md`: what each part of the `Tea` library is, in the spec's terms.
- `docs/tea-par.md`: why the Python's `Par` is the kernel's `par`, and the
  congruence a composite of tea machines inherits. An answer, checked on a
  scratch file; nothing of it is in the library.
- `docs/tea-run.md`: whether the Python's `Run` is the kernel's, the congruence
  of a run, and the law of a `Par`'s run. Its two checks are the files beside
  it; neither is in the build.
- `docs/tea-thinning.md`: which of the spec's sentences on thinning, places and
  performers are true, with the tests that show the false ones. Its two checks
  are the files beside it; neither is in the build.
- `docs/tea-places.md`: what composition in the Python rests on that nothing
  checks, and a sketch that holds the place beside the event. Its diff is the
  patch beside it.
- `docs/tea-view-inputs.md`: why an input a part's view names reaches every
  part, the law that is missing, and four mends sketched. Its Lean check is the
  file beside it, outside the build.
- `machine-parallel.md`: the owner on renaming the Python's `Par` and on a row
  of N machines, and the law that a row is a tree of pairs. Its Lean check is
  the file beside it, outside the build.
- `Mealy/`: the kernel itself; `Mealy/Example.lean` is one machine running.
- `MealyTest.lean`: how laws are tested.

The modules under `Mealy/` are the source of truth for names and signatures.
`docs/laws.md` is the source of truth for the status of each law.

## Vocabulary

- **Type code (`Ty`)**: one of `unit`, `sum a b`, `prod a b`. Every type in the
  kernel is finite and enumerable. `bit` is `sum unit unit`.
- **Pure function (`Fn a b`)**: a memoryless function, represented as data.
- **Machine (`Machine I O`)**: a state type, an initial state, and a step
  function, over any types `I` and `O`. The semantic object.
- **Term (`Term a b`)**: syntax for a machine from inputs of type `a` to outputs
  of type `b`, built from `arr`, `seq` (`⟫`), `par` (`∥`), and `loopD`.
  `Term.denote` gives the machine it stands for.
- **`loopD s init body`**: feedback through a register of type `s`. The only
  source of memory.
- **Trace equivalence (`≈`)**: two terms give the same outputs on every input
  list, starting from their initial states.
- **Normal form**: one `loopD` around one `arr`; a single Mealy machine.
- **Pass**: a rewrite on terms bundled with a proof that it preserves `≈`.

## Working rules

> [!DRAFT] agent-authored 2026-12-02, vetoable.

What the design's principles decide for the Lean, and why rules 10 to 13 are
here: `docs/principles.md`.

1. **Do not add constructors to `Term`.** Build new features as derived forms
   first. A new constructor is a recorded decision, because every `match` in the
   semantics, normalizer, and generators must grow with it.
2. **State laws with `≈`.** Use bisimulation as a proof technique, not as the
   statement. Trace equivalence is what random testing can check.
3. **State, then test, then prove.** A law enters `docs/laws.md` when it is
   stated, and its status is updated as it is tested and proved.
4. **`sorry` is allowed; hidden gaps are not.** Do not replace a `sorry` with an
   axiom, delete a statement because its proof is hard, or weaken a statement
   without recording the change in `docs/laws.md`.
5. **The core imports nothing external.** Plausible belongs to the test library
   only.
6. **Do not normalize eagerly.** `normalize` multiplies component state spaces.
   It is a target for proofs and export, not a default optimizer step.
7. **Report only what was run.** Do not describe code as compiling, a law as
   tested, or a theorem as proved unless that happened, and record the Lean
   toolchain version it happened on.
8. **Record decisions.** Reversing or adding a design decision means editing
   `docs/decisions.md` in the same change.
9. **Tool facts go stale.** `docs/tooling.md` records when each claim was
   checked. Recheck before relying on one.
10. **A statement reads as a sentence.** Read a definition's signature or a
    theorem's statement aloud: it is a true sentence about the thing, and in
    `Tea/` one the spec could hold. If it needs its proof read to be understood,
    restate or split it. ([!DRAFT] 2026-12-08, `python-rationalize`, vetoable;
    `docs/principles.md`.)
11. **Prefer the simpler statement to the shorter file.** State a law in its
    simplest form, on the record, and split a dense one into lemmas that each
    say one thing, even at the cost of lines. ([!DRAFT] 2026-12-08,
    `python-rationalize`, vetoable; `docs/principles.md`.)
12. **A premise is a hypothesis.** What a theorem needs is a named hypothesis or
    a structure's field, never a comment. In `Tea/`, each hypothesis names the
    check in the Python that discharges it; one the Python does not check is a
    finding for the Python's session. ([!DRAFT] 2026-12-08,
    `python-rationalize`, vetoable; `docs/principles.md`.)
13. **`Tea/` has the Python's kinds, and no other.** A kind the proofs want and
    `/python/tea/` lacks is tried as a derived form first; failing that it is a
    finding for the Python's session and an entry in `docs/decisions.md`, before
    it is a definition. ([!DRAFT] 2026-12-08, `python-rationalize`, vetoable;
    `docs/principles.md`.)

## Next steps, in order

> [!@bukzor] 2026-12-02, sensatim: proceed by small steps, not monolithic work.

> [!DRAFT] agent-authored 2026-12-02, vetoable.

1. Prove `m.minimal ≈ m` directly, so `minimize` no longer pays for a `decEq`
   check (`docs/decisions.md` D-017).
2. Make passes cost-aware: `dropDeadReg` can raise `CostModel.size` on a small
   register (D-016).
3. Add an example that is not a bit-level circuit, to exercise sums.
4. Agree the trace encoding of `Mealy/Export.lean` with the generalized-MVC
   replay-trace schema, once that exists.
5. Build every proof another file cites: the four checks beside the notes
   (`docs/principles.md`, "A proof that is cited is built"). ([!DRAFT]
   2026-12-08, `python-rationalize`, vetoable.)
6. The port is done when `lake test` replays every trace under `/spec/*/traces/`
   (`docs/principles.md`, "Done is said after the examples replay"). ([!DRAFT]
   2026-12-08, `python-rationalize`, vetoable.)

## Commands

- `lake build`: checks every module and prints the example's trace twice.
  Verified on Lean 4.36.0, 2026-12-02.

- `lake test`: checks every law on random machines and inputs, then replays
  every trace under `/spec/*/traces/` and checks that the generated ones are
  what the loop generates now. Fails when any disagrees. Last passed on Lean
  4.36.0, 2026-12-04; fails since 2026-12-06 ("Current state"). `docs/tea.md`
  says how to regenerate.
