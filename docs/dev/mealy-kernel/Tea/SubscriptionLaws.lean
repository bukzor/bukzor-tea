import Tea.RunLaws

/-! ## A subscription does nothing at an event of none of its sources

The spec's premise on a subscription (`python/tea/machine.py`,
`Subscription.sources`), of the two the library has. `/docs/dev/formalization.md`,
NOOP. -/

namespace Tea

variable {E : Type}

/-- At an event not of its class, `Each(C)` gives nothing and keeps its state. -/
theorem eachOf_noop (C : E → Bool) (e : E) (q : (eachOf C).State) (h : C e = false) :
    (eachOf C).step e q = ([], q) := by
  simp only [eachOf, Mealy.Machine.arr, h, Bool.false_eq_true, ↓reduceIte]
  rfl

/-- At an event of neither of its classes, `Sampled(D, at=X)` gives nothing and
    keeps its state. -/
theorem sampled_noop (D X : E → Bool) (e : E) (q : (sampled D X).State)
    (hD : D e = false) (hX : X e = false) :
    (sampled D X).step e q = ([], q) := by
  simp only [sampled, hD, hX, Bool.false_eq_true, ↓reduceIte]

/-- The messages of `Each` and `Sampled`: an event as itself, or a sample. -/
inductive BuiltinMsg (E : Type) where
  | event (e : E)
  | sample (reading takenAt : E)
  deriving DecidableEq

/-- The subscriptions built of `Each` and `Sampled`, over classes `K` of events
    `E`, where `holds k e` says whether `e` is of the class `k`. -/
inductive Builtin {K E : Type} (holds : K → E → Bool) where
  | each (c : K)
  | sampled (d x : K)
  deriving DecidableEq

instance {K E : Type} (holds : K → E → Bool) :
    Subscription (Builtin holds) E (BuiltinMsg E) K where
  machine
    | .each c => (eachOf (holds c)).seq (Mealy.Machine.arr (List.map BuiltinMsg.event))
    | .sampled d x => (sampled (holds d) (holds x)).seq
        (Mealy.Machine.arr (List.map fun s => BuiltinMsg.sample s.reading s.takenAt))
  sources
    | .each c => [c]
    | .sampled d x => [d, x]
  isOf e c := holds c e

open Subscription in
/-- Each subscription built of `Each` and `Sampled` gives nothing and keeps its
    state at an event of none of its sources: the `noop` of `Run_step_unheld`. -/
theorem builtin_noop {K : Type} (holds : K → E → Bool) (u : Builtin holds) (e : E) (q)
    (h : ∀ s ∈ sources (E := E) (M := BuiltinMsg E) u, isOf (Builtin holds) e s = false) :
    (machine u).step e q = (([] : List (BuiltinMsg E)), q) := by
  cases u with
  | each c =>
    obtain ⟨q1, q2⟩ := q
    have hc : holds c e = false := h c (by simp [sources])
    simp only [machine, Mealy.Machine.seq, eachOf_noop (holds c) e q1 hc,
      Mealy.Machine.arr, List.map_nil]
    rfl
  | sampled d x =>
    obtain ⟨q1, q2⟩ := q
    have hd : holds d e = false := h d (by simp [sources])
    have hx : holds x e = false := h x (by simp [sources])
    simp only [machine, Mealy.Machine.seq, sampled_noop (holds d) (holds x) e q1 hd hx,
      Mealy.Machine.arr, List.map_nil]
    rfl

/-- At an event of no source that a held subscription names, a run of a program
    whose subscriptions are built of `Each` and `Sampled` gives nothing and keeps
    its state. -/
theorem Run_step_unheld_builtin {K C V : Type} [DecidableEq K] [DecidableEq E]
    (holds : K → E → Bool) (P : Machine (BuiltinMsg E) C (Builtin holds) V)
    (st : (Run P : Mealy.Machine E _).State) (e : E)
    (unheld : ∀ u ∈ st.2.subscriptions, ∀ s ∈ Subscription.sources (E := E)
      (M := BuiltinMsg E) u, Subscription.isOf (Builtin holds) e s = false) :
    (Run P).step e st = ([], st) :=
  Run_step_unheld P (builtin_noop holds) st e unheld

end Tea
