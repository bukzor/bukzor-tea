/-
MealyKernel.lean  --  SKELETON. Runs with `lean MealyKernel.lean`; nothing is
proved. See CLAUDE.md.

Goal: a concrete floor for the plan.
  * four combinators over a closed universe of finite types
  * one semantics (compile every term to a Mealy step function)
  * laws stated as trace equivalence, so they are testable before proved
  * a normal form (single Mealy machine) and a verified-pass interface

Legend:  `sorry` = proof or definition still owed.   TODO = design work still owed.
Sections are ordered so that each depends only on the ones above it.
-/
import Mealy.Opt

namespace Mealy

namespace Machine

/-! ### Running example: detect two consecutive ones (docs/background.md)

The state is the previous input. The output is `input AND state`. -/

def twoOnes : Machine .bit .bit :=
  mealy .bit (Ty.ofBool false) <| Fn.ofFun fun v =>
    (Ty.ofBool (Ty.toBool v.1 && Ty.toBool v.2), v.1)

def bits (ns : List Nat) : List Ty.bit.denote := ns.map fun n => Ty.ofBool (n == 1)

#eval " ".intercalate <| (twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) = bits [0, 0, 1, 0, 0, 1, 1] := by
  decide


#eval " ".intercalate <| (twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1]) = twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) := by
  decide

end Machine


/-! ## 9. Property testing: in `MealyKernelTest.lean` (needs Plausible). -/

end Mealy
