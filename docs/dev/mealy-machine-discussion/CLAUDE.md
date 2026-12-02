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

When this file was written the repository held three artifacts and the docs
listed below. If that has changed, update this section first.

- `MealyKernel.lean`
  - What: single-file skeleton of the whole design, in ten sections, with the
    running example from `docs/background.md` as `Machine.twoOnes`.
  - Status: `lean MealyKernel.lean` exits 0 on Lean 4.36.0 with no Lake project.
    It prints the example's trace, `0 0 1 0 0 1 1`, and checks it by `decide`.
    The laws, the congruence lemmas, `normalize_correct` and `fuseArr` are
    proved. Still `sorry`: `decEq_correct`, the passes `dropDeadReg` and
    `minimize`, and the section 10 exporters.
- `MealyKernelTest.lean`
  - What: section 9 of the skeleton (generators, `checkLaw`), which imports
    Plausible.
  - Status: never type-checked; it needs a Lake project.
- `docs/project-factorization.md`
  - What: the proposed multi-file layout.
  - Status: a plan. Nothing in it is implemented, and its `lakefile.toml` has
    not been run.

No toolchain is pinned and there is no `lakefile.toml`. No law has been tested
with random inputs.

Branch `wip/mealy-lake-project` holds the same kernel as a building Lake
project, split into modules under the namespace `Mealy`. It is the destination;
its proofs are ported (`convergence.md`), and the split is what remains.

## Where to look

- `docs/decisions.md`: why it is designed this way; what is settled and what is
  open.
- `docs/background.md`: what a Mealy machine is, and the theory the kernel rests
  on.
- `docs/laws.md`: which laws exist, and which are tested or proved.
- `docs/tooling.md`: which external tools matter, and which were ruled out.
- `docs/project-factorization.md`: how the code should be split into files and
  libraries.
- `MealyKernel.lean`: what the design looks like concretely, and one machine
  running.
- `MealyKernelTest.lean`: how laws are meant to be tested.

`MealyKernel.lean` is the source of truth for names and signatures until it is
split. `docs/laws.md` is the source of truth for the status of each law.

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

> [!@bukzor] 2026-12-02, sensatim: the destination is the state of
> `wip/mealy-lake-project`; get there by small steps, not monolithic work.

1. Pin the toolchain, add a `lakefile.toml`, and split the file into the layout
   from `docs/project-factorization.md` (the namespace becomes `Mealy`).
2. Type-check `MealyKernelTest.lean` under Lake, then test every law in
   `docs/laws.md` and update its status.
3. Prove `decEq_correct`; write `dropDeadReg` and `minimize`.

## Commands

- `lean MealyKernel.lean`: checks the skeleton and prints the example's trace.
  Verified on Lean 4.36.0, 2026-12-02.

Once a `lakefile.toml` exists the intended commands are `lake build` and
`lake test`; neither is verified. Replace them here with the commands that
actually work, and the toolchain version, as soon as step 1 is done.
