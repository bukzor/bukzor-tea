import Mealy.Machine
import Mealy.Derived

namespace Mealy

namespace Term

/-! ## 4. Semantics: every term IS a Mealy machine

The state type is computed from the syntax. No streams, no codata. -/

def stateTy {a b : Ty} : Term a b → Ty
  | .arr _          => .unit
  | .seq m n        => .prod m.stateTy n.stateTy
  | .par m n        => .prod m.stateTy n.stateTy
  | .loopD s _ body => .prod s body.stateTy

def init {a b : Ty} : (m : Term a b) → m.stateTy.denote
  | .arr _          => ()
  | .seq m n        => (m.init, n.init)
  | .par m n        => (m.init, n.init)
  | .loopD _ i body => (i, body.init)

/-- One clock tick: input and current state in, output and next state out. -/
def step {a b : Ty} : (m : Term a b) → a.denote → m.stateTy.denote → b.denote × m.stateTy.denote
  | .arr f, x, _ => (f.eval x, ())
  -- Projections, not pair patterns: the elaborator does not unfold `stateTy`
  -- to see that the state is a pair, and `simp` unfolds this form cleanly.
  | .seq m n, x, st =>
      let r := m.step x st.1
      let q := n.step r.1 st.2
      (q.1, (r.2, q.2))
  | .par m n, x, st =>
      let r := m.step x.1 st.1
      let q := n.step x.2 st.2
      ((r.1, q.1), (r.2, q.2))
  | .loopD _ _ body, x, st =>
      let r := body.step (x, st.1) st.2
      (r.1.1, (r.1.2, r.2))

/-- The Mealy machine a term denotes. -/
def denote {a b : Ty} (m : Term a b) : Machine a.denote b.denote :=
  ⟨m.stateTy.denote, m.init, m.step⟩

def runFrom {a b : Ty} (m : Term a b) : m.stateTy.denote → List a.denote → List b.denote
  | _,  []      => []
  | st, x :: xs => let (y, st') := m.step x st; y :: runFrom m st' xs

/-- The simulator. Everything testable goes through this. -/
def run {a b : Ty} (m : Term a b) (xs : List a.denote) : List b.denote :=
  m.runFrom m.init xs

theorem runFrom_denote {a b : Ty} (m : Term a b) (st : m.stateTy.denote)
    (xs : List a.denote) : m.runFrom st xs = m.denote.runFrom st xs := by
  induction xs generalizing st with
  | nil => rfl
  | cons x xs ih => simp [runFrom, Machine.runFrom, ih, denote]

theorem run_denote {a b : Ty} (m : Term a b) : m.run = m.denote.run :=
  funext fun xs => runFrom_denote m m.init xs

theorem runFrom_length {a b : Ty} (m : Term a b) (st : m.stateTy.denote)
    (xs : List a.denote) : (m.runFrom st xs).length = xs.length := by
  induction xs generalizing st with
  | nil => rfl
  | cons x xs ih => simp [runFrom, ih]

theorem run_length {a b : Ty} (m : Term a b) (xs : List a.denote) :
    (m.run xs).length = xs.length := runFrom_length m _ xs

theorem runFrom_take {a b : Ty} (m : Term a b) (st : m.stateTy.denote)
    (xs : List a.denote) (k : Nat) :
    (m.runFrom st xs).take k = m.runFrom st (xs.take k) := by
  induction xs generalizing st k with
  | nil => simp [runFrom]
  | cons x xs ih => cases k with
    | zero => simp [runFrom]
    | succ k => simp [runFrom, ih]

/-- Causality: the first `k` outputs depend only on the first `k` inputs. -/
theorem run_causal {a b : Ty} (m : Term a b) (xs ys : List a.denote) (k : Nat)
    (h : xs.take k = ys.take k) : (m.run xs).take k = (m.run ys).take k := by
  simp [run, runFrom_take, h]

end Term

end Mealy
