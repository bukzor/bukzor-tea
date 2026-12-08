import Tea.Subscription

/-! ## Thinning

Which events of a dense source a host may leave out of what it gives
`Sampled`. `/spec/README.md`, "What the formalization is owed", 1. -/

namespace Tea

variable {E : Type}

/-- `Thins D X pending xs ys`: `ys` is `xs` with some events of `D` left out,
    and after one is left out an event of `D` is kept before the next event of
    `X` that is not of `D`. `pending` says one has been left out since an event
    of `D` was last kept. -/
inductive Thins (D X : E → Bool) : Bool → List E → List E → Prop
  | nil (pending : Bool) : Thins D X pending [] []
  | keepReading {pending : Bool} {xs ys : List E} (e : E) :
      D e = true → Thins D X false xs ys → Thins D X pending (e :: xs) (e :: ys)
  | keepOther {pending : Bool} {xs ys : List E} (e : E) :
      D e = false → (pending = true → X e = false) → Thins D X pending xs ys →
      Thins D X pending (e :: xs) (e :: ys)
  | leaveOut {pending : Bool} {xs ys : List E} (e : E) :
      D e = true → Thins D X true xs ys → Thins D X pending (e :: xs) ys

/-- At an event of `D`, `sampled D X` gives nothing and keeps it as the
    latest. -/
theorem sampled_step_reading (D X : E → Bool) {e : E} (hD : D e = true)
    (latest : (sampled D X).State) : (sampled D X).step e latest = ([], some e) := by
  simp [sampled, hD]

/-- At an event of neither `D` nor `X`, `sampled D X` gives nothing and keeps
    its state. -/
theorem sampled_step_neither (D X : E → Bool) {e : E} (hD : D e = false) (hX : X e = false)
    (latest : (sampled D X).State) : (sampled D X).step e latest = ([], latest) := by
  simp [sampled, hD, hX]

/-- From any two states, equal unless a reading is pending, `sampled D X`
    gives the same samples at a stream as at a thinning of it. -/
theorem sampled_thins_from (D X : E → Bool) {pending : Bool} {xs ys : List E}
    (h : Thins D X pending xs ys) (s t : (sampled D X).State)
    (hst : pending = false → s = t) :
    ((sampled D X).runFrom s xs).flatten = ((sampled D X).runFrom t ys).flatten := by
  induction h generalizing s t with
  | nil => rfl
  | keepReading e hD _ ih =>
    simp only [Mealy.Machine.runFrom, sampled_step_reading D X hD, List.flatten_cons,
      List.nil_append]
    exact ih _ _ fun _ => rfl
  | @keepOther pending _ _ e hD hX _ ih =>
    cases pending with
    | false =>
      cases hst rfl
      simp only [Mealy.Machine.runFrom, List.flatten_cons]
      rw [ih _ _ fun _ => rfl]
    | true =>
      simp only [Mealy.Machine.runFrom, sampled_step_neither D X hD (hX rfl),
        List.flatten_cons, List.nil_append]
      exact ih _ _ fun h => absurd h (by decide)
  | leaveOut e hD _ ih =>
    simp only [Mealy.Machine.runFrom, sampled_step_reading D X hD, List.flatten_cons,
      List.nil_append]
    exact ih _ _ fun h => absurd h (by decide)

/-- **Thinning.** `Sampled(D, at=X)` gives the same samples at a stream as at
    a thinning of it. -/
theorem sampled_thins (D X : E → Bool) {xs ys : List E} (h : Thins D X false xs ys) :
    ((sampled D X).run xs).flatten = ((sampled D X).run ys).flatten :=
  sampled_thins_from D X h _ _ fun _ => rfl

end Tea
