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
import Mealy.Laws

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


/-! ## 7. Normal form: one register around one pure function -/

/-- The step function of a term, reified as a pure function term. -/
def stepFn {a b : Ty} (m : Machine a b) : Fn (.prod a m.stateTy) (.prod b m.stateTy) :=
  Fn.ofFun fun p => m.step p.1 p.2

theorem stepFn_eval {a b : Ty} (m : Machine a b) (x : a.denote) (st : m.stateTy.denote) :
    m.stepFn.eval (x, st) = m.step x st := by
  simp [stepFn, Fn.eval_ofFun]

def normalize {a b : Ty} (m : Machine a b) : Machine a b :=
  .loopD m.stateTy m.init (.arr m.stepFn)

theorem normalize_correct {a b : Ty} (m : Machine a b) : m.normalize ≈ m :=
  TraceEq.of_map (fun st => st.1) rfl
    (by intro st x; simp [step, normalize, stepFn_eval])

#eval " ".intercalate <| (twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1]) = twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) := by
  decide

-- NOTE: `normalize` multiplies component state spaces. It is a target for
-- proofs and export, not something to run eagerly inside the optimizer.

end Machine


/-! ## 8. Optimizer interface -/

open Machine in
/-- A rewrite that carries its own soundness proof. -/
structure Pass where
  run   : {a b : Ty} → Machine a b → Machine a b
  sound : ∀ {a b : Ty} (m : Machine a b), run m ≈ m

def Pass.andThen (p q : Pass) : Pass where
  run   := fun m => q.run (p.run m)
  sound := fun m => Machine.TraceEq.trans (q.sound _) (p.sound m)

/-- Cost model. Start crude and target-neutral: register values plus term size.
    What "cheaper" means belongs to a target, so this should become a parameter. -/
def Machine.cost {a b : Ty} : Machine a b → Nat
  | .arr f          => f.size
  | .seq m n        => m.cost + n.cost
  | .par m n        => m.cost + n.cost
  | .loopD s _ body => s.card + body.cost

namespace Machine

def seqFuse {a b c : Ty} : Machine a b → Machine b c → Machine a c
  | .arr f, .arr g => .arr (.comp f g)
  | m, n => m ⟫ n

def parFuse {a b c d : Ty} : Machine a b → Machine c d → Machine (.prod a c) (.prod b d)
  | .arr f, .arr g => .arr (Fn.prodMap f g)
  | m, n => m ∥ n

/-- Merge adjacent pure parts, bottom-up. -/
def fuse {a b : Ty} : Machine a b → Machine a b
  | .arr f          => .arr f
  | .seq m n        => seqFuse m.fuse n.fuse
  | .par m n        => parFuse m.fuse n.fuse
  | .loopD s i body => .loopD s i body.fuse

theorem seqFuse_equiv {a b c : Ty} (m : Machine a b) (n : Machine b c) :
    seqFuse m n ≈ m ⟫ n := by
  unfold seqFuse; split
  · exact TraceEq.symm (arr_seq_arr _ _)
  · exact TraceEq.refl _

theorem parFuse_equiv {a b c d : Ty} (m : Machine a b) (n : Machine c d) :
    parFuse m n ≈ m ∥ n := by
  unfold parFuse; split
  · exact TraceEq.symm (arr_par_arr _ _)
  · exact TraceEq.refl _

theorem fuse_equiv {a b : Ty} : (m : Machine a b) → m.fuse ≈ m
  | .arr _          => TraceEq.refl _
  | .seq m n        => TraceEq.trans (seqFuse_equiv _ _) (seq_congr (fuse_equiv m) (fuse_equiv n))
  | .par m n        => TraceEq.trans (parFuse_equiv _ _) (par_congr (fuse_equiv m) (fuse_equiv n))
  | .loopD _ _ body => loopD_congr (fuse_equiv body)

end Machine

def fuseArr     : Pass := ⟨Machine.fuse, Machine.fuse_equiv⟩
def dropDeadReg : Pass := sorry   -- remove registers whose value never reaches an output
def minimize    : Pass := sorry   -- partition refinement on the normal form
-- A minimized machine may have any number `k` of states. Its state type is a
-- `k`-fold `sum` of `unit`, so no code goes unused.


/-! ## 9. Property testing: in `MealyKernelTest.lean` (needs Plausible). -/


/-! ## 10. Later: exporters (not needed for the single-focus plan)

def toAiger   {a b : Ty} (m : Machine a b) : String := sorry   -- normal form -> AND/latch netlist
def toAlloy   {a b : Ty} (m : Machine a b) : String := sorry
-/

end Mealy
