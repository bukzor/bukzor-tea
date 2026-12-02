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

/-! ## Equivalence

Trace equivalence is the testable definition; bisimulation is the proof technique. -/

def TraceEq (M N : Machine I O) : Prop := ∀ xs, M.run xs = N.run xs

instance : HasEquiv (Machine I O) := ⟨TraceEq⟩

theorem TraceEq.refl (M : Machine I O) : M ≈ M := fun _ => rfl
theorem TraceEq.symm {M N : Machine I O} (h : M ≈ N) : N ≈ M :=
  fun xs => (h xs).symm
theorem TraceEq.trans {M N P : Machine I O} (h₁ : M ≈ N) (h₂ : N ≈ P) : M ≈ P :=
  fun xs => (h₁ xs).trans (h₂ xs)

theorem TraceEq.equivalence : Equivalence (@TraceEq I O) :=
  ⟨TraceEq.refl, TraceEq.symm, TraceEq.trans⟩

def Bisim (M N : Machine I O) : Prop :=
  ∃ R : M.State → N.State → Prop,
    R M.init N.init ∧
    ∀ sm sn, R sm sn → ∀ x,
      (M.step x sm).1 = (N.step x sn).1 ∧ R (M.step x sm).2 (N.step x sn).2

theorem runFrom_eq_of_bisim {M N : Machine I O} (R : M.State → N.State → Prop)
    (hR : ∀ sm sn, R sm sn → ∀ x,
      (M.step x sm).1 = (N.step x sn).1 ∧ R (M.step x sm).2 (N.step x sn).2) :
    ∀ xs sm sn, R sm sn → M.runFrom sm xs = N.runFrom sn xs
  | [], _, _, _ => rfl
  | x :: xs, sm, sn, h => by
      have hx := hR sm sn h x
      simp [runFrom, hx.1, runFrom_eq_of_bisim R hR xs _ _ hx.2]

theorem Bisim.sound {M N : Machine I O} : Bisim M N → M ≈ N :=
  fun ⟨R, h0, hR⟩ xs => runFrom_eq_of_bisim R hR xs _ _ h0

/-- Prove `≈` by giving the state of `N` as a function of the state of `M`. -/
theorem TraceEq.of_map {M N : Machine I O} (φ : M.State → N.State) (h0 : N.init = φ M.init)
    (hs : ∀ s x, (M.step x s).1 = (N.step x (φ s)).1 ∧
                 (N.step x (φ s)).2 = φ (M.step x s).2) : M ≈ N :=
  Bisim.sound ⟨fun s t => t = φ s, h0, fun s _ ht x => ht ▸ hs s x⟩

theorem bisim_iff_traceEq (M N : Machine I O) : Bisim M N ↔ M ≈ N :=
  ⟨Bisim.sound, fun h =>
    ⟨fun sm sn => ∀ xs, M.runFrom sm xs = N.runFrom sn xs, h, fun sm sn hR x =>
      ⟨by have := hR [x]; simpa [runFrom] using this,
       fun xs => by have := hR (x :: xs); simp [runFrom] at this; exact this.2⟩⟩⟩

/-! ## Composition

The record-level forms of the kernel's four combinators. Each mirrors the
matching case of `Term.step`, so a term denotes their composite. -/

/-- A memoryless machine: `f` applied to each input. -/
def arr (f : I → O) : Machine I O :=
  ⟨Unit, (), fun x _ => (f x, ())⟩

end Machine

end Mealy
