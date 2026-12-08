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

/-- `takesBeforeReading D X es`: an event of `X` that is not of `D` comes in
    `es` before any event of `D`. -/
def takesBeforeReading (D X : E → Bool) : List E → Bool
  | [] => false
  | e :: es => if D e then false else if X e then true else takesBeforeReading D X es

/-- A host that keeps only the latest event of `D` before each event of `X`:
    it drops each event of `D` that another event of `D` follows before any
    event of `X` that is not of `D`, and each one after the last such event of
    `X`. -/
def latestOnly (D X : E → Bool) : List E → List E
  | [] => []
  | e :: es =>
    if D e && !takesBeforeReading D X es then latestOnly D X es
    else e :: latestOnly D X es

/-- With a reading pending, `latestOnly D X` thins a stream that takes no
    sample before its next reading; with none pending, any stream. -/
theorem latestOnly_thins_from (D X : E → Bool) {pending : Bool} (xs : List E)
    (h : pending = true → takesBeforeReading D X xs = false) :
    Thins D X pending xs (latestOnly D X xs) := by
  induction xs generalizing pending with
  | nil => exact .nil pending
  | cons e es ih =>
    cases hD : D e with
    | true =>
      cases hT : takesBeforeReading D X es with
      | true =>
        simp only [latestOnly, hD, hT, Bool.not_true, Bool.and_false]
        exact .keepReading e hD (ih fun h => absurd h (by decide))
      | false =>
        simp only [latestOnly, hD, hT, Bool.not_false, Bool.and_self, ite_true]
        exact .leaveOut e hD (ih fun _ => hT)
    | false =>
      simp only [latestOnly, hD, Bool.false_and]
      cases hX : X e with
      | true =>
        cases pending with
        | false =>
          exact .keepOther e hD (fun h => absurd h (by decide))
            (ih fun h => absurd h (by decide))
        | true =>
          have := h rfl
          simp [takesBeforeReading, hD, hX] at this
      | false =>
        refine .keepOther e hD (fun _ => hX) (ih fun hp => ?_)
        have := h hp
        simpa [takesBeforeReading, hD, hX] using this

/-- **Thinning is of use.** The host that keeps only the latest event of `D`
    before each event of `X` gives `Sampled(D, at=X)` a thinning of the stream. -/
theorem latestOnly_thins (D X : E → Bool) (xs : List E) :
    Thins D X false xs (latestOnly D X xs) :=
  latestOnly_thins_from D X xs fun h => absurd h (by decide)

/-! ### The spec's wording

The spec says which events a thinning keeps: every event that is not of `D`,
and of those of `D` at least the latest before each event of `X`. Here each
event of a stream is marked kept or left out, and `KeepsLatest` says that of
the marks. -/

/-- The stream a marking is of. -/
def Marked.all (marked : List (E × Bool)) : List E := marked.map (·.1)

/-- The events a marking keeps. -/
def Marked.kept (marked : List (E × Bool)) : List E := (marked.filter (·.2)).map (·.1)

/-- A marking leaves out only events of `D`, and keeps the latest event of `D`
    before each event of `X`: one of `D` with an event of `X` after it, and no
    event of `D` between them, is kept. -/
def KeepsLatest (D X : E → Bool) (marked : List (E × Bool)) : Prop :=
  (∀ p ∈ marked, p.2 = false → D p.1 = true) ∧
  ∀ (before : List (E × Bool)) (r : E) (k : Bool) (between : List (E × Bool))
    (x : E) (kx : Bool) (after : List (E × Bool)),
    marked = before ++ (r, k) :: between ++ (x, kx) :: after →
    D r = true → X x = true → (∀ p ∈ between, D p.1 = false) → k = true

/-- A marking that keeps the latest event of `D` before each event of `X` keeps
    it in any of its tails. -/
theorem KeepsLatest.drop {D X : E → Bool} {front rest : List (E × Bool)}
    (h : KeepsLatest D X (front ++ rest)) : KeepsLatest D X rest := by
  refine ⟨fun p hp => h.1 p (List.mem_append_right _ hp), ?_⟩
  intro before r k between x kx after hm
  exact h.2 (front ++ before) r k between x kx after (by simp [hm])

/-- `KeepsReadingFirst D X marked`: the marking keeps an event of `D` before its
    first event of `X` that is not of `D`, if it has one. -/
def KeepsReadingFirst (D X : E → Bool) : List (E × Bool) → Prop
  | [] => True
  | p :: rest =>
    if D p.1 = true then p.2 = true ∨ KeepsReadingFirst D X rest
    else X p.1 = false ∧ KeepsReadingFirst D X rest

/-- If a marking that keeps the latest event of `D` before each event of `X`
    leaves out an event of `D`, and no event of `D` follows it in `between`,
    then what follows `between` keeps an event of `D` before its first event
    of `X` that is not of `D`. -/
theorem keepsReadingFirst_of_leftOut {D X : E → Bool} {r : E} (hr : D r = true)
    (between rest : List (E × Bool)) (hb : ∀ p ∈ between, D p.1 = false)
    (h : KeepsLatest D X ((r, false) :: between ++ rest)) : KeepsReadingFirst D X rest := by
  induction rest generalizing r between with
  | nil => trivial
  | cons p rest ih =>
    obtain ⟨e, k⟩ := p
    cases hD : D e with
    | true =>
      cases k with
      | true => simp [KeepsReadingFirst, hD]
      | false =>
        have hrest : KeepsReadingFirst D X rest :=
          ih hD [] (by simp) (by simpa using h.drop (front := (r, false) :: between))
        simp [KeepsReadingFirst, hD, hrest]
    | false =>
      have hX : X e = false := by
        cases hX : X e with
        | false => rfl
        | true =>
          have := h.2 [] r false between e k rest (by simp) hr hX hb
          exact absurd this (by decide)
      have hrest : KeepsReadingFirst D X rest := by
        refine ih hr (between ++ [(e, k)]) ?_ (by simpa using h)
        intro p hp
        simp only [List.mem_append, List.mem_singleton] at hp
        rcases hp with hp | rfl
        · exact hb p hp
        · exact hD
      simp [KeepsReadingFirst, hD, hX, hrest]

/-- With a reading pending, what a marking keeps thins the stream if the
    marking keeps the latest event of `D` before each event of `X` and keeps an
    event of `D` before its first event of `X` that is not of `D`; with none
    pending, if it keeps the latest event of `D` before each event of `X`. -/
theorem thins_of_keepsLatest_from (D X : E → Bool) {pending : Bool}
    (marked : List (E × Bool)) (h : KeepsLatest D X marked)
    (hp : pending = true → KeepsReadingFirst D X marked) :
    Thins D X pending (Marked.all marked) (Marked.kept marked) := by
  induction marked generalizing pending with
  | nil => exact .nil pending
  | cons p rest ih =>
    obtain ⟨e, k⟩ := p
    have hrest : KeepsLatest D X rest := h.drop (front := [(e, k)])
    cases k with
    | true =>
      simp only [Marked.all, Marked.kept, List.map_cons, List.filter_cons, ite_true] at ih ⊢
      cases hD : D e with
      | true => exact .keepReading e hD (ih hrest fun h => absurd h (by decide))
      | false =>
        have hfirst : pending = true → X e = false ∧ KeepsReadingFirst D X rest :=
          fun hp' => by simpa [KeepsReadingFirst, hD] using hp hp'
        exact .keepOther e hD (fun hp' => (hfirst hp').1) (ih hrest fun hp' => (hfirst hp').2)
    | false =>
      simp only [Marked.all, Marked.kept, List.map_cons, List.filter_cons] at ih ⊢
      simp only [Bool.false_eq_true, ite_false]
      have hD : D e = true := h.1 (e, false) (by simp) rfl
      exact .leaveOut e hD
        (ih hrest fun _ => keepsReadingFirst_of_leftOut hD [] rest (by simp) (by simpa using h))

/-- **The spec's thinning is a thinning.** What a marking keeps, if it keeps
    the latest event of `D` before each event of `X`, thins the stream. -/
theorem thins_of_keepsLatest (D X : E → Bool) (marked : List (E × Bool))
    (h : KeepsLatest D X marked) :
    Thins D X false (Marked.all marked) (Marked.kept marked) :=
  thins_of_keepsLatest_from D X marked h fun h => absurd h (by decide)

/-- **Thinning, in the spec's words.** `Sampled(D, at=X)` gives the same samples
    at a stream as at what a marking of it keeps, if the marking keeps the
    latest event of `D` before each event of `X`. -/
theorem sampled_keepsLatest (D X : E → Bool) (marked : List (E × Bool))
    (h : KeepsLatest D X marked) :
    ((sampled D X).run (Marked.all marked)).flatten =
      ((sampled D X).run (Marked.kept marked)).flatten :=
  sampled_thins D X (thins_of_keepsLatest D X marked h)

end Tea
