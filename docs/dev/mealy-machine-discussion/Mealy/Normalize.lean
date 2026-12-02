import Mealy.Laws

/-! # Normal form: one register around one pure function

`normalize` multiplies component state spaces, and `stepFn` is a table. It is
a target for proofs and export, not a default optimizer step. -/

namespace Mealy.Machine

/-- The step function of a term, reified as a pure function term. -/
def stepFn {a b : Ty} (m : Machine a b) : Fn (.prod a m.stateTy) (.prod b m.stateTy) :=
  Fn.ofFun fun p => m.step p.1 p.2

theorem stepFn_eval {a b : Ty} (m : Machine a b) (x : a.denote) (st : m.stateTy.denote) :
    m.stepFn.eval (x, st) = m.step x st := Fn.eval_ofFun _ _

def normalize {a b : Ty} (m : Machine a b) : Machine a b :=
  mealy m.stateTy m.init m.stepFn

/-- Every term is trace-equivalent to a single Mealy machine. -/
theorem normalize_correct {a b : Ty} (m : Machine a b) : m.normalize ≈ m :=
  TraceEq.of_map (fun st => st.1) rfl
    (by intro st x; simp [step, normalize, mealy, stepFn_eval])

end Mealy.Machine
