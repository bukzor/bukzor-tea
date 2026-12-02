/-
MealyKernelTest.lean  --  UNCHECKED SKETCH. Section 9 of `MealyKernel.lean`.

This file has never been type-checked: importing `MealyKernel` and `Plausible`
needs a Lake project, and none exists yet. See CLAUDE.md.
-/
import MealyKernel
import Plausible

namespace MealyKernel

/-! ## 9. Property testing

Laws quantify over typed terms, so generators are indexed by the types. -/

open Plausible in
def genVal (t : Ty) : Gen t.denote := sorry
open Plausible in
def genFn (a b : Ty) (size : Nat) : Gen (Fn a b) := sorry
open Plausible in
def genMachine (a b : Ty) (size : Nat) : Gen (Machine a b) := sorry   -- keep state types tiny
open Plausible in
def genTy (size : Nat) : Gen Ty := sorry

/-- Existential package so a random test can pick the types too. -/
structure SomeMachine where
  a : Ty
  b : Ty
  m : Machine a b

/-- Bounded check: do two machines agree on every input of length <= `k`? -/
def agreeUpTo {a b : Ty} (m n : Machine a b) (k : Nat) : Bool := sorry

/-- Test a candidate law: generate a term, apply both sides, compare traces. -/
def checkLaw (lhs rhs : SomeMachine → Option SomeMachine) (trials : Nat := 200) : IO Bool := sorry

-- Example of intended use (uncomment when generators exist):
-- #eval checkLaw (fun ⟨_, _, m⟩ => some ⟨_, _, .arr .id ⟫ m⟩) (fun x => some x)
-- #eval checkLaw (fun ⟨_, _, m⟩ => some ⟨_, _, m.normalize⟩)   (fun x => some x)

-- TODO: shrinking for `Machine` (drop a combinator, shrink a state type), so that
--       counterexamples come back as small machines.

end MealyKernel
