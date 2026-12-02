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
import Mealy.Example

namespace Mealy

/-! ## 9. Property testing: in `MealyKernelTest.lean` (needs Plausible). -/

end Mealy
