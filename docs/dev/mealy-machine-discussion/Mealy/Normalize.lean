import Mealy.Laws

namespace Mealy

namespace Machine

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

-- NOTE: `normalize` multiplies component state spaces. It is a target for
-- proofs and export, not something to run eagerly inside the optimizer.

end Machine

end Mealy
