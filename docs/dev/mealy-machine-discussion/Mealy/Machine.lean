namespace Mealy

/-! ## The Mealy machine as a record

A state type, an initial state and a step function, over arbitrary input and
output types. Nothing here needs finiteness; every term of the kernel denotes
one of these (`Term.denote`). -/

structure Machine (I O : Type) where
  State : Type
  init : State
  /-- One clock tick: input and current state in, output and next state out. -/
  step : I → State → O × State

namespace Machine

variable {I O : Type}

def runFrom (M : Machine I O) : M.State → List I → List O
  | _,  []      => []
  | st, x :: xs => let (y, st') := M.step x st; y :: runFrom M st' xs

/-- The simulator: outputs for a finite input list, from the initial state. -/
def run (M : Machine I O) (xs : List I) : List O :=
  M.runFrom M.init xs

theorem runFrom_length (M : Machine I O) (st : M.State) (xs : List I) :
    (M.runFrom st xs).length = xs.length := by
  induction xs generalizing st with
  | nil => rfl
  | cons x xs ih => simp [runFrom, ih]

theorem run_length (M : Machine I O) (xs : List I) :
    (M.run xs).length = xs.length := runFrom_length M _ xs

theorem runFrom_take (M : Machine I O) (st : M.State) (xs : List I) (k : Nat) :
    (M.runFrom st xs).take k = M.runFrom st (xs.take k) := by
  induction xs generalizing st k with
  | nil => simp [runFrom]
  | cons x xs ih => cases k with
    | zero => simp [runFrom]
    | succ k => simp [runFrom, ih]

/-- Causality: the first `k` outputs depend only on the first `k` inputs. -/
theorem run_causal (M : Machine I O) (xs ys : List I) (k : Nat)
    (h : xs.take k = ys.take k) : (M.run xs).take k = (M.run ys).take k := by
  simp [run, runFrom_take, h]

end Machine

end Mealy
