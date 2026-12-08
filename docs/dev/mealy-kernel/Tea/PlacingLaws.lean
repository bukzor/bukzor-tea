import Tea.Row
import Tea.Thinning

/-! ## A subscription in its place

What `placing i machine` gives, and the laws a subscription keeps when it is
held at index `i` of a row. `python/tea/par.py`, `Placing`, `InPlace`. -/

namespace Tea

variable {E M : Type} [Places E]

/-- At an event at another index, a subscription in its place gives nothing and
    keeps its state. -/
theorem placing_step_elsewhere (i : Nat) (machine : Mealy.Machine E (List M)) {e : E}
    (h : Places.un i e = none) (s : (placing i machine).State) :
    (placing i machine).step e s = ([], s) := by
  obtain ⟨u, t⟩ := s
  simp [placing, Mealy.Machine.seq, Mealy.Machine.arr, Mealy.Machine.opt, h]
  rfl

/-- At an event `e` that is `e'` at index `i`, or is `e'` in no place, a
    subscription in its place gives what its machine gives at `e'`, and goes
    where its machine goes. -/
theorem placing_step_here (i : Nat) (machine : Mealy.Machine E (List M)) {e e' : E}
    (h : Places.un i e = some e') (s : (placing i machine).State) :
    (placing i machine).step e s =
      ((machine.step e' s.2).1, (s.1, (machine.step e' s.2).2)) := by
  obtain ⟨u, t⟩ := s
  simp [placing, Mealy.Machine.seq, Mealy.Machine.arr, Mealy.Machine.opt, h]
  rfl

/-- Equivalent machines, each in the same place, are equivalent. -/
theorem placing_congr (i : Nat) {m m' : Mealy.Machine E (List M)} (h : m ≈ m') :
    placing i m ≈ placing i m' :=
  Mealy.Machine.seq_congr (Mealy.Machine.TraceEq.refl _) (Mealy.Machine.opt_congr h)

/-- From any state, down a list of events a subscription in its place gives,
    joined, what its machine gives from the state it is in down the events at
    its place and in no place. -/
theorem runFrom_placing (i : Nat) (machine : Mealy.Machine E (List M))
    (s : (placing i machine).State) (es : List E) :
    ((placing i machine).runFrom s es).flatten =
      (machine.runFrom s.2 (es.filterMap (Places.un i))).flatten := by
  induction es generalizing s with
  | nil => rfl
  | cons e es ih =>
    cases h : Places.un i e with
    | none =>
      simp only [Mealy.Machine.runFrom, placing_step_elsewhere i machine h,
        List.flatten_cons, List.nil_append, List.filterMap_cons, h]
      exact ih s
    | some e' =>
      simp only [Mealy.Machine.runFrom, placing_step_here i machine h,
        List.flatten_cons, List.filterMap_cons, h]
      exact congrArg ((machine.step e' s.snd).fst ++ ·) (ih (s.1, (machine.step e' s.snd).snd))

/-- Down a list of events, a subscription in its place gives, joined, what its
    machine gives down the events at its place and in no place. -/
theorem run_placing (i : Nat) (machine : Mealy.Machine E (List M)) (es : List E) :
    ((placing i machine).run es).flatten =
      (machine.run (es.filterMap (Places.un i))).flatten :=
  runFrom_placing i machine _ es

/-- If at each event outside a set `inside` a machine gives nothing and keeps
    its state, then so does a subscription in its place at each event that is at
    another index, or is an event outside `inside` there. -/
theorem placing_noop (i : Nat) (machine : Mealy.Machine E (List M)) (inside : E → Bool)
    (noop : ∀ s x, inside x = false → machine.step x s = ([], s))
    (e : E) (hout : Places.un i e = none ∨ ∃ e', Places.un i e = some e' ∧ inside e' = false)
    (s : (placing i machine).State) :
    (placing i machine).step e s = ([], s) := by
  rcases hout with h | ⟨e', h, hin⟩
  · exact placing_step_elsewhere i machine h s
  · rw [placing_step_here i machine h s, noop s.2 e' hin]
    rfl

/-- **At depth.** Down a list of events, a subscription in a place within a
    place gives, joined, what its machine gives down the events that reach it
    through both: those at the outer index or in no place, and of those, as
    they are given there, those at the inner index or in no place. -/
theorem run_placing_within (i j : Nat) (machine : Mealy.Machine E (List M)) (es : List E) :
    ((placing j (placing i machine)).run es).flatten =
      (machine.run ((es.filterMap (Places.un j)).filterMap (Places.un i))).flatten := by
  rw [run_placing, run_placing]

/-- **Thinning, in a place.** If the events at index `i` and in no place of a
    stream are a thinning of those of another, `Sampled(D, at=X)` in its place
    gives the same samples at the one as at the other. -/
theorem placing_sampled_thins (i : Nat) (D X : E → Bool) {xs ys : List E}
    (h : Thins D X false (xs.filterMap (Places.un i)) (ys.filterMap (Places.un i))) :
    ((placing i (sampled D X)).run xs).flatten =
      ((placing i (sampled D X)).run ys).flatten := by
  rw [run_placing, run_placing]
  exact sampled_thins D X h

/-- At an event at another index, the machine of a row's subscription gives
    nothing and keeps its state. -/
theorem inPlace_step_elsewhere {n : Nat} {S : Type} {U Msg : Fin n → Type}
    [∀ i, Subscription (U i) E (Msg i) S] (u : Σ i, U i) {e : E}
    (h : Places.un u.1.val e = none)
    (s : (Subscription.machine (E := E) (M := Σ i, Msg i) (S := S) u).State) :
    (Subscription.machine (E := E) (M := Σ i, Msg i) (S := S) u).step e s = ([], s) := by
  obtain ⟨⟨⟨⟩, v⟩, ⟨⟩⟩ := s
  have hp := placing_step_elsewhere u.1.val (Subscription.machine u.2) h ((), v)
  simp only [Subscription.machine, Mealy.Machine.seq, Mealy.Machine.arr]
  exact (congrArg (fun r => (r.1.map fun m => (⟨u.1, m⟩ : Σ i, Msg i), r.2, ())) hp).trans rfl

end Tea
