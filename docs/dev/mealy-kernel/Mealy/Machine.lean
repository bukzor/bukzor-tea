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

theorem run_arr (f : I → O) (xs : List I) : (arr f).run xs = xs.map f := by
  unfold run
  generalize (arr f).init = s
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [runFrom, List.map]; exact congrArg _ ih

/-- Run `M`, feed its output to `N` within the same tick. -/
def seq {A B C : Type} (M : Machine A B) (N : Machine B C) : Machine A C :=
  ⟨M.State × N.State, (M.init, N.init), fun x st =>
    let r := M.step x st.1
    let q := N.step r.1 st.2
    (q.1, (r.2, q.2))⟩

theorem runFrom_seq {A B C : Type} (M : Machine A B) (N : Machine B C)
    (s : M.State) (t : N.State) (xs : List A) :
    (M.seq N).runFrom (s, t) xs = N.runFrom t (M.runFrom s xs) := by
  induction xs generalizing s t with
  | nil => rfl
  | cons x xs ih => simp only [runFrom]; exact congrArg _ (ih _ _)

theorem run_seq {A B C : Type} (M : Machine A B) (N : Machine B C) (xs : List A) :
    (M.seq N).run xs = N.run (M.run xs) := runFrom_seq M N _ _ xs

/-- Congruence: equivalent parts may be swapped inside any context.
    Needed before any rewrite can be applied under a combinator. -/
theorem seq_congr {A B C : Type} {M M' : Machine A B} {N N' : Machine B C}
    (hm : M ≈ M') (hn : N ≈ N') : M.seq N ≈ M'.seq N' := by
  obtain ⟨Rm, hm0, hmS⟩ := (bisim_iff_traceEq _ _).2 hm
  obtain ⟨Rn, hn0, hnS⟩ := (bisim_iff_traceEq _ _).2 hn
  refine Bisim.sound ⟨fun s t => Rm s.1 t.1 ∧ Rn s.2 t.2, ⟨hm0, hn0⟩, ?_⟩
  intro s t h x
  have h1 := hmS _ _ h.1 x
  have h2 := hnS _ _ h.2 (M.step x s.1).1
  simp only [seq]
  rw [← h1.1]
  exact ⟨h2.1, h1.2, h2.2⟩

/-- Run `M` and `N` side by side on a pair; both advance on every tick. -/
def par {A B C D : Type} (M : Machine A B) (N : Machine C D) : Machine (A × C) (B × D) :=
  ⟨M.State × N.State, (M.init, N.init), fun x st =>
    let r := M.step x.1 st.1
    let q := N.step x.2 st.2
    ((r.1, q.1), (r.2, q.2))⟩

theorem runFrom_par {A B C D : Type} (M : Machine A B) (N : Machine C D)
    (s : M.State) (t : N.State) (xs : List (A × C)) :
    (M.par N).runFrom (s, t) xs
      = (M.runFrom s (xs.map Prod.fst)).zip (N.runFrom t (xs.map Prod.snd)) := by
  induction xs generalizing s t with
  | nil => rfl
  | cons x xs ih =>
    simp only [runFrom, List.map, List.zip_cons_cons]; exact congrArg _ (ih _ _)

theorem run_par {A B C D : Type} (M : Machine A B) (N : Machine C D) (xs : List (A × C)) :
    (M.par N).run xs = (M.run (xs.map Prod.fst)).zip (N.run (xs.map Prod.snd)) :=
  runFrom_par M N _ _ xs

theorem par_congr {A B C D : Type} {M M' : Machine A B} {N N' : Machine C D}
    (hm : M ≈ M') (hn : N ≈ N') : M.par N ≈ M'.par N' := by
  obtain ⟨Rm, hm0, hmS⟩ := (bisim_iff_traceEq _ _).2 hm
  obtain ⟨Rn, hn0, hnS⟩ := (bisim_iff_traceEq _ _).2 hn
  refine Bisim.sound ⟨fun s t => Rm s.1 t.1 ∧ Rn s.2 t.2, ⟨hm0, hn0⟩, ?_⟩
  intro s t h x
  have h1 := hmS _ _ h.1 x.1
  have h2 := hnS _ _ h.2 x.2
  simp only [par]
  rw [h1.1, h2.1]
  exact ⟨rfl, h1.2, h2.2⟩

/-- Feedback through a register of type `S`, initially `i`: the body sees the
    register's value beside each input and writes its next value. -/
def loopD (S : Type) (i : S) (body : Machine (I × S) (O × S)) : Machine I O :=
  ⟨S × body.State, (i, body.init), fun x st =>
    let r := body.step (x, st.1) st.2
    (r.1.1, (r.1.2, r.2))⟩

theorem loopD_congr {S : Type} {i : S} {F F' : Machine (I × S) (O × S)}
    (h : F ≈ F') : loopD S i F ≈ loopD S i F' := by
  obtain ⟨R, h0, hS⟩ := (bisim_iff_traceEq _ _).2 h
  refine Bisim.sound ⟨fun s t => s.1 = t.1 ∧ R s.2 t.2, ⟨rfl, h0⟩, ?_⟩
  intro s t hst x
  have h1 := hS _ _ hst.2 (x, s.1)
  simp only [loopD]
  rw [← hst.1, h1.1]
  exact ⟨rfl, rfl, h1.2⟩

end Machine

end Mealy
