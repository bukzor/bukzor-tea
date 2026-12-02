# Laws

A catalog of every theorem stated in `MealyKernel.lean`, with its status. This
file is the source of truth for status; the Lean file is the source of truth for
the exact statement.

**No law here has been type-checked, tested, or proved.** The statements were
written by hand in an uncompiled file. Expect some to need correction once they
meet the type checker or a random test, which is the purpose of the workflow.

## Status values

| Status  | Meaning                                                                   |
| ------- | ------------------------------------------------------------------------- |
| stated  | Written as a theorem with `sorry`. May not type-check.                    |
| checked | Type-checks on the pinned toolchain.                                      |
| tested  | Survived property testing. Record the trial count and generator sizes.    |
| proved  | No `sorry` in the proof or anything it depends on.                        |
| refuted | A counterexample was found. Keep the entry and record the counterexample. |

## Notation

| Notation      | Meaning                                                        |
| ------------- | -------------------------------------------------------------- |
| `m ⟫ n`       | `M.seq m n`: run `m`, feed its output to `n`                   |
| `m ∥ n`       | `M.par m n`: run both on a pair                                |
| `arr f`       | lift a pure function `f : Fn a b`                              |
| `loopD s i f` | feedback through a register of type `s` with initial value `i` |
| `delay s i`   | `loopD s i (arr swap)`                                         |
| `m ≈ n`       | trace equivalence: equal outputs on every input list           |

`⟫` and `∥` associate to the right, and `∥` binds tighter than `⟫`.

---

## A. Category laws

| Name        | Statement                   | Status |
| ----------- | --------------------------- | ------ |
| `seq_assoc` | `(m ⟫ n) ⟫ p ≈ m ⟫ (n ⟫ p)` | stated |
| `id_seq`    | `arr id ⟫ m ≈ m`            | stated |
| `seq_id`    | `m ⟫ arr id ≈ m`            | stated |

## B. Pure parts fuse

| Name          | Statement                                 | Status |
| ------------- | ----------------------------------------- | ------ |
| `arr_seq_arr` | `arr f ⟫ arr g ≈ arr (comp f g)`          | stated |
| `arr_par_arr` | `arr f ∥ arr g ≈ arr (prodMap f g)`       | stated |
| `arr_ext`     | if `f.eval = g.eval` then `arr f ≈ arr g` | stated |

These three are what the first optimizer pass, `fuseArr`, relies on.

## C. Parallel composition

| Name       | Statement                                   | Status |
| ---------- | ------------------------------------------- | ------ |
| `exchange` | `(m ∥ n) ⟫ (m' ∥ n') ≈ (m ⟫ m') ∥ (n ⟫ n')` | stated |

## D. Feedback

| Name                 | Statement                                                                      | Status |
| -------------------- | ------------------------------------------------------------------------------ | ------ |
| `loop_tighten_left`  | `h ⟫ loopD s i f ≈ loopD s i ((h ∥ arr id) ⟫ f)`                               | stated |
| `loop_tighten_right` | `loopD s i f ⟫ h ≈ loopD s i (f ⟫ (h ∥ arr id))`                               | stated |
| `loop_merge`         | `loopD s i (loopD t j f) ≈ loopD (s × t) (i, j) (arr assocL ⟫ f ⟫ arr assocR)` | stated |

The tightening laws move a machine into or out of a loop it does not interact
with. `loop_merge` collapses nested registers into one register on a pair, and
is the main step toward the normal form.

## E. Registers

| Name              | Statement                                      | Status |
| ----------------- | ---------------------------------------------- | ------ |
| `delay_par_delay` | `delay s i ∥ delay t j ≈ delay (s × t) (i, j)` | stated |

## F. Congruence

Needed before any law can be applied underneath a combinator.

| Name                  | Statement                                       | Status |
| --------------------- | ----------------------------------------------- | ------ |
| `seq_congr`           | if `m ≈ m'` and `n ≈ n'` then `m ⟫ n ≈ m' ⟫ n'` | stated |
| `par_congr`           | if `m ≈ m'` and `n ≈ n'` then `m ∥ n ≈ m' ∥ n'` | stated |
| `loopD_congr`         | if `f ≈ f'` then `loopD s i f ≈ loopD s i f'`   | stated |
| `TraceEq.equivalence` | `≈` is reflexive, symmetric, and transitive     | stated |

`loopD_congr` deserves early testing. Trace equivalence of the bodies is from
their own initial states, while the loop feeds them a register value that
varies, so the statement is the one most likely to hide a subtlety.

## G. Semantics and metatheory

Not rewrite laws, but facts the rest depends on.

| Name                | Statement                                        | Status |
| ------------------- | ------------------------------------------------ | ------ |
| `Ty.elems_complete` | every value of a type code appears in `elems`    | stated |
| `Fn.eval_ofFun`     | `(ofFun f).eval = f`: the `Fn` basis is complete | stated |
| `run_length`        | `(m.run xs).length = xs.length`                  | stated |
| `run_causal`        | equal input prefixes give equal output prefixes  | stated |
| `bisim_iff_traceEq` | `Bisim m n ↔ m ≈ n`                              | stated |
| `decEq_correct`     | `decEq m n = true ↔ m ≈ n`                       | stated |
| `stepFn_eval`       | the reified step function evaluates to `step`    | stated |
| `normalize_correct` | `m.normalize ≈ m`                                | stated |

`normalize_correct` is the normal-form theorem: every term is trace-equivalent
to a single Mealy machine.

---

## Planned, not yet stated

| Law                                                                | Blocker                                                 |
| ------------------------------------------------------------------ | ------------------------------------------------------- |
| Sliding: move a pure function across the register                  | Needs a statement that handles the initial value        |
| Symmetric monoidal structure of `∥`: identity, associativity, swap | Only needs writing down                                 |
| Retiming                                                           | Shifts timing; needs the relation in decisions.md O-001 |
| Moore to Mealy, Mealy to Moore                                     | Same                                                    |
| `registered` is `m` delayed by one step                            | Same                                                    |
| Minimization preserves `≈`                                         | Needs decisions.md O-002 settled                        |

## Adding or changing a law

1. State it as a theorem with `sorry` in the appropriate `Laws/` file (or the
   Laws section of `MealyKernel.lean` before the split).
2. Add a row here with status `stated`.
3. Add a test in the test library and run it. Update the status, with the trial
   count.
4. Prove it. Update the status.
5. If it is refuted, keep the row, mark it `refuted`, and record the
   counterexample. If the statement is corrected, add the corrected law as a new
   row.
