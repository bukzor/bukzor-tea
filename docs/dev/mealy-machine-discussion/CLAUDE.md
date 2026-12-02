# CLAUDE.md

Orientation for anyone, human or agent, working in this repository.

## What this project is

A small kernel for building and optimizing finite-state machines with outputs
(Mealy machines), written in Lean 4.

- Machines are terms built from four combinators over finite types.
- Every term has a computable semantics: a state type, an initial state, and a
  one-tick step function. A Mealy machine is therefore the normal form of a
  term, not a primitive.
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

## Current state (2026-12-02)

If the list below no longer matches the repository, update this section first.

- `Mealy.lean`, `Mealy/*.lean`
  - What: the kernel as a Lake library, one module per layer, with the running
    example from `docs/background.md` as `Machine.twoOnes` in
    `Mealy/Example.lean`.
  - Status: `lake build` passes on Lean 4.36.0 (pinned in `lean-toolchain`). It
    prints the example's trace, `0 0 1 0 0 1 1`, for the machine and for its
    normal form, and checks both by `decide`. The laws, the congruence lemmas,
    `normalize_correct`, `fuseArr` and `decEq_correct` are proved. The passes
    `dropDeadReg` and `minimize` are sound by a `decEq` check on their result,
    not by a proof of the rewrite. Nothing in the build is `sorry`; the
    exporters are a comment.
- `MealyTest.lean`
  - What: the test library: Plausible generators and one `checkLaw` per law.
  - Status: `lake test` passes on Lean 4.36.0. Each of the 13 laws agrees on 200
    random cases of 4 inputs each. The random seed is not fixed, so a failure
    may not reproduce on rerun.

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
- `Mealy/`: the kernel itself; `Mealy/Example.lean` is one machine running.
- `MealyTest.lean`: how laws are tested.

The modules under `Mealy/` are the source of truth for names and signatures.
`docs/laws.md` is the source of truth for the status of each law.

## Vocabulary

- **Type code (`Ty`)**: one of `unit`, `sum a b`, `prod a b`. Every type in the
  kernel is finite and enumerable. `bit` is `sum unit unit`.
- **Pure function (`Fn a b`)**: a memoryless function, represented as data.
- **Term (`Machine a b`)**: a machine from inputs of type `a` to outputs of type
  `b`, built from `arr`, `seq` (`⟫`), `par` (`∥`), and `loopD`.
- **`loopD s init body`**: feedback through a register of type `s`. The only
  source of memory.
- **Trace equivalence (`≈`)**: two terms give the same outputs on every input
  list, starting from their initial states.
- **Normal form**: one `loopD` around one `arr`; a single Mealy machine.
- **Pass**: a rewrite on terms bundled with a proof that it preserves `≈`.

## Working rules

> [!DRAFT] agent-authored 2026-12-02, vetoable.

1. **Do not add constructors to `Machine`.** Build new features as derived forms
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

## Next steps, in order

> [!@bukzor] 2026-12-02, sensatim: proceed by small steps, not monolithic work.

> [!DRAFT] agent-authored 2026-12-02, vetoable.

1. Prove `m.minimal ≈ m` directly, so `minimize` no longer pays for a `decEq`
   check (`docs/decisions.md` D-017).
2. Make passes cost-aware: `dropDeadReg` can raise `CostModel.size` on a small
   register (D-016).
3. Fix the random seed of `lake test`, so a failure reproduces.
4. Add an example that is not a bit-level circuit, to exercise sums.

## Commands

- `lake build`: checks every module and prints the example's trace twice.
  Verified on Lean 4.36.0, 2026-12-02.

- `lake test`: checks every law on random machines and inputs, and fails when
  one disagrees. Verified on Lean 4.36.0, 2026-12-02.
