# Law catalog

The algebraic laws of the basis, with status. Laws are the rewrite rules of the
structural optimizer, so each one needs a precise statement, a test, a proof,
and a known orientation.

**Keep this file in step with the code:** update it in the same change that
adds, tests, proves or renames a law. Lean names refer to `MealyBasis.lean`
until it is split (see `project-factorization.md`).

## Status lifecycle

`proposed` → `stated` (in Lean, `sorry`) → `tested` (property test passes; no
counterexample) → `proved` (compiles, no `sorry`) → `simp` (tagged `@[simp]` or
added to the rewrite set, with an orientation).

As of 2026-12-02 **nothing has been compiled**, so no law is above `stated`, and
`Comb.eval_comp` (`rfl`) is unverified.

## Notation

`⋙` is `seq`, `⊠` is `par`, `≋` is behavioural equivalence (`BehEq`: equal `run`
on every finite input list). `lift f` is stateless; `delay c` is the unit delay;
`fb s c m` is feedback through a delay.

## A. Laws in the skeleton

| ID  | Name                            | Statement                                       | Lean name             | Status                       | Rewrite direction / notes                                                                       |
| --- | ------------------------------- | ----------------------------------------------- | --------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------- |
| L1  | Pure evaluation of composition  | `(f.comp g).eval = g.eval ∘ f.eval`             | `Comb.eval_comp`      | stated (by `rfl`, unchecked) | Definitional; not a rewrite rule.                                                               |
| L2  | Fuse pure stages                | `lift f ⋙ lift g ≋ lift (f.comp g)`             | `lift_comp`           | stated                       | Left → right. Always cost-reducing (one stage, no extra wires).                                 |
| L3  | Sequential associativity        | `(m ⋙ n) ⋙ k ≋ m ⋙ (n ⋙ k)`                     | `seq_assoc`           | stated                       | Normalize to right-nested; not an optimization, a canonical form.                               |
| L4  | Parallel/sequential interchange | `(m₁ ⋙ n₁) ⊠ (m₂ ⋙ n₂) ≋ (m₁ ⊠ m₂) ⋙ (n₁ ⊠ n₂)` | `par_seq_interchange` | stated                       | Either way; choose by backend (parallel stages vs. fused pipelines).                            |
| L5  | Retiming                        | `lift f ⋙ delay (f c) ≋ delay c ⋙ lift f`       | `retime`              | stated                       | Direction is a cost decision (balance logic depth around registers); needs a cost model.        |
| L6  | Sequential congruence           | `m ≋ m' → n ≋ n' → m ⋙ n ≋ m' ⋙ n'`             | `seq_congr`           | stated                       | Needed so rewrites apply under context.                                                         |
| L7  | Parallel congruence             | `m ≋ m' → n ≋ n' → m ⊠ n ≋ m' ⊠ n'`             | `par_congr`           | stated                       | As above.                                                                                       |
| L8  | Feedback congruence             | `m ≋ m' → fb s c m ≋ fb s c m'`                 | `fb_congr`            | stated                       | **Hard:** needs a bisimulation, not plain trace equivalence from init (see `decisions.md`, D5). |

## B. Definitional equalities (should hold by unfolding)

| ID  | Statement                                             | Notes                                                               |
| --- | ----------------------------------------------------- | ------------------------------------------------------------------- |
| B1  | `mealy s s₀ f = fb s s₀ (lift f)`                     | Definition. A Mealy machine is `fb` over a combinational body.      |
| B2  | `delay c = fb c (lift swap)`                          | Definition. Output is the stored value; the new state is the input. |
| B3  | `moore s s₀ g t = mealy s s₀ (dup ; ((snd ; g) ⊗ t))` | Definition.                                                         |

## C. Proposed laws (not yet in the file)

State each carefully before adding it; the type-indexed wiring makes statements
fiddly. These are proposals from the design discussion, **not yet checked**.

| ID  | Name                                | Informal statement                                                                                    | Why it matters                                                                                            |
| --- | ----------------------------------- | ----------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| P1  | Identity / unit                     | `lift id ⋙ m ≋ m ≋ m ⋙ lift id`                                                                       | Cleans up generated terms.                                                                                |
| P2  | Parallel associativity and symmetry | `par` is associative and commutative up to a pure re-wiring                                           | Lets `flatten` reassociate state tuples.                                                                  |
| P3  | State re-encoding (sliding)         | For a pure bijection `e : S ≅ S'`: `fb S c m ≋ fb S' (e c) m'` where `m'` is `m` rewired with `e`     | The basis of state-encoding optimization (one-hot, Gray, minimal). Special case of the trace sliding law. |
| P4  | Vanishing                           | Nested feedback `fb s c (fb t d m)` equals one feedback over the product state `s × t` (up to wiring) | Flattening nested machines; core of `flatten` for `fb`.                                                   |
| P5  | Superposing                         | `n ⊠ fb s c m ≋ fb s c (n ⊠ m)` up to wiring                                                          | Pulls an unrelated machine inside or outside a feedback.                                                  |
| P6  | Dead state elimination              | If neither the output nor the other state components depend on a state component, drop it             | Cheapest big win after minimization.                                                                      |
| P7  | Delay of a constant                 | `lift (const v) ⋙ delay c` is `const v` after step 0                                                  | Constant propagation through registers.                                                                   |
| P8  | Moore/Mealy relation                | `mealy` with output independent of input ≋ a registered-output wrapper, up to a one-step shift        | Documents the output-delay relationship.                                                                  |
| P9  | Retiming across `par`               | Retiming commutes with `par`                                                                          | Needed to apply L5 in context.                                                                            |
| P10 | Yanking                             | Trace yanking; with `fb` this is `B2`                                                                 | Probably free from the definition.                                                                        |

## D. Meta-theorems (not laws, but the same bookkeeping)

| ID  | Statement                                                                  | Lean name           | Status                                                     |
| --- | -------------------------------------------------------------------------- | ------------------- | ---------------------------------------------------------- |
| M1  | `m ≋ m.flatten.toM` (flattening preserves behaviour)                       | `M.flatten_correct` | stated; `flatten` itself is `sorry` in three of four cases |
| M2  | `Bisim m n → m ≋ n`                                                        | `Bisim.sound`       | stated                                                     |
| M3  | A decidable bisimulation checker is sound and complete for finite machines | (not written)       | proposed                                                   |
| M4  | Minimization yields a machine with a `Bisim` certificate to the input      | (not written)       | proposed                                                   |

## Adding a law

1. Add a row here with status `proposed`. Write the statement in plain notation
   and say _why it matters_.
2. Add the Lean statement with `sorry`; set status `stated`.
3. Write the property test (compare `run` on random inputs, never structure) and
   run it. Set status `tested`, or fix the statement.
4. Prove it. Set status `proved`. Record any proof technique worth reusing.
5. If it should drive rewriting, tag `@[simp]` (or add to the custom set),
   record the **orientation** and any side conditions, and set status `simp`.
6. Never weaken a statement to make a proof go through without recording why in
   `decisions.md`.
