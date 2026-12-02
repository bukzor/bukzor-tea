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

When this file was written the repository held two artifacts and the docs listed
below. If that has changed, update this section first.

| File                            | What it is                                                | Status                                                                                                                                                         |
| ------------------------------- | --------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `MealyKernel.lean`              | Single-file skeleton of the whole design, in ten sections | Sections 1 to 8 type-check on Lean 4.36.0 once `import Plausible` and section 9 are removed. Every proof and several definitions are `sorry`, so nothing runs. |
| `docs/project-factorization.md` | A saved chat turn proposing the multi-file layout         | A plan. Nothing in it is implemented, and its `lakefile.toml` has not been run.                                                                                |

No toolchain is pinned and there is no `lakefile.toml`. Nothing here has been
tested or proved.

Branch `wip/mealy-lake-project` holds a building Lake project for a variant of
the kernel, with the laws proved. It is evidence for `docs/decisions.md` O-008,
not the plan of record.

### Known issues in the skeleton

- `import Plausible` heads the file, so it cannot be checked without Lake, and
  it contradicts working rule 5 until the split.
- The `DecidableEq` and `Repr` instances for `Ty.denote` are `sorry`, so `#eval`
  and `decide` are blocked on any machine.
- Section 9 (generators, `checkLaw`) has never met the type checker.
- There is no example machine in Lean. `docs/background.md` has one in prose.

## Where to look

| Question                                                          | Read                            |
| ----------------------------------------------------------------- | ------------------------------- |
| Why is it designed this way? What is settled, what is open?       | `docs/decisions.md`             |
| What is a Mealy machine, and what theory does the kernel rest on? | `docs/background.md`            |
| Which laws exist, and which are tested or proved?                 | `docs/laws.md`                  |
| Which external tools matter, and which were ruled out?            | `docs/tooling.md`               |
| How should the code be split into files and libraries?            | `docs/project-factorization.md` |
| What does the design look like concretely?                        | `MealyKernel.lean`              |

`MealyKernel.lean` is the source of truth for names and signatures until it is
split. `docs/laws.md` is the source of truth for the status of each law.

## Vocabulary

- **Type code (`Ty`)**: one of `unit`, `bit`, `prod a b`. Every type in the
  kernel is finite and enumerable.
- **Pure function (`Fn a b`)**: a memoryless function, represented as data.
- **Term (`M a b`)**: a machine from inputs of type `a` to outputs of type `b`,
  built from `arr`, `seq` (`⟫`), `par` (`∥`), and `loopD`.
- **`loopD s init body`**: feedback through a register of type `s`. The only
  source of memory.
- **Trace equivalence (`≈`)**: two terms give the same outputs on every input
  list, starting from their initial states.
- **Normal form**: one `loopD` around one `arr`; a single Mealy machine.
- **Pass**: a rewrite on terms bundled with a proof that it preserves `≈`.

## Working rules

> [!DRAFT] agent-authored 2026-12-02, vetoable.

1. **Do not add constructors to `M`.** Build new features as derived forms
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

1. Pin a toolchain, add a `lakefile.toml`, and split the skeleton into the
   eight-file starting layout from `docs/project-factorization.md` (the
   namespace becomes `Mealy`).
2. Get `Ty`, `Fn`, `Term`, and `Semantics` compiling, so that `run` executes.
3. Write the generators and the `checkLaw` harness.
4. Test every law in `docs/laws.md` and update its status.
5. Prove the congruence lemmas, then the laws the first pass (`fuseArr`) needs.

## Commands

None are verified yet. Once a `lakefile.toml` exists the intended commands are
`lake build` and `lake test`. Replace this section with the commands that
actually work, and the toolchain version, as soon as step 1 is done.
