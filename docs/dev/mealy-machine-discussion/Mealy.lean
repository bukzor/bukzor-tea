/-
Mealy.lean  --  SKELETON. The library root; `lake build` builds it. Nothing is
proved. See CLAUDE.md.

Goal: a concrete floor for the plan.
  * four combinators over a closed universe of finite types
  * one semantics (compile every term to a Mealy step function)
  * laws stated as trace equivalence, so they are testable before proved
  * a normal form (single Mealy machine) and a verified-pass interface

Legend:  `sorry` = proof or definition still owed.   TODO = design work still owed.
Modules are ordered so that each depends only on the ones above it.

Property testing lives in `MealyTest.lean` (needs Plausible); run `lake test`.
-/
import Mealy.Machine
import Mealy.MachineLaws
import Mealy.Timing
import Mealy.Ty
import Mealy.Fn
import Mealy.Term
import Mealy.Derived
import Mealy.Semantics
import Mealy.Equiv
import Mealy.Laws
import Mealy.Normalize
import Mealy.Opt
import Mealy.Export
import Mealy.Example
