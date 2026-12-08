import Tea.Row

/-! ## The laws of a row

What `Tea/Row.lean`'s row and pair are, in the kernel's terms: a message steps
only its own part; the pair is the kernel's `par` between two pure functions; a
row of `n + 1` is the pair of its first part and the row of the rest; so a part
of a row may be replaced by an equivalent one. -/

namespace Tea

open Mealy.Machine (arr seq_congr par_congr TraceEq)

/-! ### A message steps its own part -/

/-- `upd s i x` holds `x` at `i`. -/
theorem upd_same {n : Nat} {S : Fin n → Type} (s : ∀ i, S i) (i : Fin n) (x : S i) :
    upd s i x i = x := by simp [upd]

/-- `upd s i x` holds what `s` holds at every index but `i`. -/
theorem upd_ne {n : Nat} {S : Fin n → Type} (s : ∀ i, S i) {i j : Fin n} (x : S i)
    (h : j ≠ i) : upd s i x j = s j := by simp [upd, Ne.symm h]

/-- A message at `i` leaves part `i` in the state its own `update` gives. -/
theorem row_update_at {n : Nat} (σ : Fin n → Sig) (p : ∀ i, Part (σ i))
    (s : ∀ i, (p i).State) (i : Fin n) (m : (σ i).M) :
    ((row σ p).update s ⟨i, m⟩).1 i = ((p i).update (s i) m).1 :=
  upd_same s i _

/-- A message at `i` leaves every other part where it was. -/
theorem row_update_other {n : Nat} (σ : Fin n → Sig) (p : ∀ i, Part (σ i))
    (s : ∀ i, (p i).State) {i j : Fin n} (m : (σ i).M) (h : j ≠ i) :
    ((row σ p).update s ⟨i, m⟩).1 j = s j :=
  upd_ne s _ h

/-! ### The pair is the kernel's `par` -/

section Pair
variable {σ τ : Sig}

/-- What the pair is given, handed to its parts: a message at `0` to the first,
    one at `1` to the second, and nothing to the other part. -/
def route : Option (Σ i, (Sig.two σ τ i).M) → Option σ.M × Option τ.M
  | none => (none, none)
  | some ⟨0, m⟩ => (some m, none)
  | some ⟨1, m⟩ => (none, some m)

/-- What the two parts give, as the pair gives it: what each caused and holds,
    the first's at `0` then the second's at `1`, and both views. -/
def merge : Output σ.C σ.U σ.V × Output τ.C τ.U τ.V →
    Output (Σ i, (Sig.two σ τ i).C) (Σ i, (Sig.two σ τ i).U) (∀ i, (Sig.two σ τ i).V)
  | (a, b) =>
    ⟨a.caused.map (fun c => ⟨0, c⟩) ++ b.caused.map (fun c => ⟨1, c⟩),
     a.subscriptions.map (fun u => ⟨0, u⟩) ++ b.subscriptions.map (fun u => ⟨1, u⟩),
     fun i => match i with
       | 0 => a.view
       | 1 => b.view⟩

/-- The pair is the kernel's `par` of its two parts, between two pure
    functions: `route` before, `merge` after. -/
theorem pair_term (a : Part σ) (b : Part τ) :
    (pair a b).obs ≈ ((arr route).seq (a.obs.par b.obs)).seq (arr merge) := by
  refine TraceEq.of_map (fun s => (((), (s 0, s 1)), ())) rfl ?_
  intro (s : ∀ i, _) x
  rcases x with _ | ⟨i, m⟩
  · refine ⟨?_, rfl⟩
    simp [Machine.obs, Machine.shown, Mealy.Machine.seq, Mealy.Machine.par, arr, route, merge,
      pair, row, List.finRange_succ]
    exact ⟨rfl, funext fun i => match i with | 0 => rfl | 1 => rfl⟩
  · match i, m with
    | 0, m | 1, m =>
      refine ⟨?_, ?_⟩
      · simp [Machine.obs, Machine.step, Machine.shown, Mealy.Machine.seq,
          Mealy.Machine.par, arr, route, merge, pair, row, List.finRange_succ, upd]
        refine ⟨rfl, rfl, funext fun i => ?_⟩
        match i with
        | 0 => rfl
        | 1 => rfl
      · simp [Machine.obs, Machine.step, Mealy.Machine.seq, Mealy.Machine.par, arr, route,
          merge, pair, row, upd]

/-- A part of a pair may be replaced by an equivalent one. -/
theorem pair_congr {a a' : Part σ} {b b' : Part τ} (ha : a ≈ a') (hb : b ≈ b') :
    pair a b ≈ pair a' b' :=
  ((pair_term a b).trans
    (seq_congr (seq_congr (TraceEq.refl _) (par_congr ha hb)) (TraceEq.refl _))).trans
    (pair_term a' b').symm

/-- The pair's state with `x` as the first part's and `y` as the second's. -/
def pairState {a : Part σ} {b : Part τ} (x : a.State) (y : b.State) : (pair a b).State :=
  fun j => match j with
    | 0 => x
    | 1 => y

end Pair

/-! ### A row is a tree of pairs -/

/-- The types of a row's parts, as the types of one part. -/
abbrev Sig.row {n : Nat} (σ : Fin n → Sig) : Sig :=
  ⟨Σ i, (σ i).M, Σ i, (σ i).C, Σ i, (σ i).U, ∀ i, (σ i).V⟩

section Succ
variable {n : Nat} (σ : Fin (n + 1) → Sig)

/-- The types of the rest of a row: its parts after the first. -/
abbrev Sig.rest : Fin n → Sig := fun i => σ i.succ

/-- A message to a row of `n + 1`, as a message to the pair of its first part
    and the row of the rest: index `0` is the first, index `i + 1` is index `i`
    of the rest. -/
def splitPlace : (Σ i, (σ i).M) → Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).M
  | ⟨i, x⟩ =>
    Fin.cases (motive := fun i => (σ i).M → Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).M)
      (fun x => ⟨0, x⟩) (fun i x => ⟨1, ⟨i, x⟩⟩) i x

/-- A cause of the pair of the first part and the row of the rest, at its index
    in the row. -/
def joinCause : (Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).C) → Σ i, (σ i).C
  | ⟨0, c⟩ => ⟨0, c⟩
  | ⟨1, ⟨i, c⟩⟩ => ⟨i.succ, c⟩

/-- A subscription of the pair of the first part and the row of the rest, at
    its index in the row. -/
def joinSubscription : (Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).U) → Σ i, (σ i).U
  | ⟨0, u⟩ => ⟨0, u⟩
  | ⟨1, ⟨i, u⟩⟩ => ⟨i.succ, u⟩

/-- An output of the pair of the first part and the row of the rest, as the
    row's: its causes and subscriptions at their indexes in the row, and its two
    views as one view at each index. -/
def joinOutput (o : Output (Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).C)
      (Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).U)
      (∀ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).V)) :
    Output (Σ i, (σ i).C) (Σ i, (σ i).U) (∀ i, (σ i).V) :=
  ⟨o.caused.map (joinCause σ), o.subscriptions.map (joinSubscription σ),
   fun i => Fin.cases (motive := fun i => (σ i).V) (o.view 0) (o.view 1) i⟩

variable (p : ∀ i, Part (σ i))

/-- The pair of a row's first part and the row of the rest. -/
abbrev firstAndRest : Machine (Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).M)
    (Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).C)
    (Σ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).U)
    (∀ j, (Sig.two (σ 0) (Sig.row (Sig.rest σ)) j).V) :=
  pair (τ := Sig.row (Sig.rest σ)) (p 0) (row (Sig.rest σ) fun i => p i.succ)

/-- A row's state, as the state of the pair of its first part and the row of
    the rest. -/
def splitState (s : ∀ i, (p i).State) : (firstAndRest σ p).State :=
  pairState (s 0) (fun i => s i.succ)

/-- A row's first state is the pair's first state. -/
theorem splitState_init : splitState σ p (row σ p).init = (firstAndRest σ p).init :=
  funext fun j => match j with
    | 0 => rfl
    | 1 => rfl

/-- What a row's state shows and holds is what the pair's shows and holds, at
    the row's indexes. -/
theorem row_shown_succ (s : ∀ i, (p i).State) :
    (row σ p).shown s = joinOutput σ ((firstAndRest σ p).shown (splitState σ p s)) := by
  simp only [Machine.shown, joinOutput, Output.mk.injEq, List.map_nil, true_and]
  refine ⟨?_, funext fun i => Fin.cases rfl (fun i => rfl) i⟩
  simp [row, firstAndRest, pair, splitState, pairState, List.finRange_succ, List.flatMap_map]
  erw [List.map_map, List.map_flatMap]
  refine congrArg (_ ++ ·) (congrArg (List.flatMap · _) (funext fun i => ?_))
  erw [List.map_map]
  rfl

/-- A row's step at a message leaves the state the pair's step leaves at the
    message split, and causes what it causes, at the row's indexes. -/
theorem row_update_succ (s : ∀ i, (p i).State) (m : Σ i, (σ i).M) :
    splitState σ p ((row σ p).update s m).1 =
        ((firstAndRest σ p).update (splitState σ p s) (splitPlace σ m)).1 ∧
      ((firstAndRest σ p).update (splitState σ p s) (splitPlace σ m)).2.map (joinCause σ) =
        ((row σ p).update s m).2 := by
  obtain ⟨i, x⟩ := m
  revert x
  refine Fin.cases ?_ (fun i => ?_) i <;> intro x <;> refine ⟨funext fun j => ?_, ?_⟩
  · match j with
    | 0 => simp [splitState, pairState, firstAndRest, pair, row, upd, splitPlace]
    | 1 =>
      simp [splitState, pairState, firstAndRest, pair, row, upd, splitPlace]
      exact funext fun k => by simp [(Fin.succ_ne_zero k).symm]
  · simp [firstAndRest, pair, row, splitPlace,splitState, pairState]
    rfl
  · match j with
    | 0 =>
      simp [splitState, pairState, firstAndRest, pair, row, upd, splitPlace]
      exact fun h => absurd h (Fin.succ_ne_zero i)
    | 1 =>
      simp [splitState, pairState, firstAndRest, pair, row, upd, splitPlace]
      funext k
      by_cases h : i = k
      · subst h; simp [upd]
      · simp [upd, h]
  · simp [firstAndRest, pair, row, splitPlace,splitState, pairState]
    erw [List.map_map, List.map_map]
    rfl

/-- A row of `n + 1` parts is the pair of its first part and the row of the
    rest, behind a pure renaming of places before and after. -/
theorem row_succ :
    (row σ p).obs ≈
      ((arr (Option.map (splitPlace σ))).seq (firstAndRest σ p).obs).seq (arr (joinOutput σ)) := by
  refine TraceEq.of_map (fun s => (((), splitState σ p s), ()))
    (congrArg (fun t => (((), t), ())) (splitState_init σ p).symm) ?_
  intro (s : ∀ i, (p i).State) x
  rcases x with _ | m
  · exact ⟨row_shown_succ σ p s, rfl⟩
  · obtain ⟨h1, h2⟩ := row_update_succ σ p s m
    have hs := row_shown_succ σ p ((row σ p).update s m).1
    rw [h1] at hs
    simp only [Machine.shown, joinOutput, Output.mk.injEq] at hs
    refine ⟨?_, ?_⟩
    · simp only [Machine.obs, Machine.step, Mealy.Machine.seq, arr, Option.map, joinOutput,
        Output.mk.injEq]
      exact ⟨h2.symm, hs.2⟩
    · simp only [Machine.obs, Machine.step, Mealy.Machine.seq, arr, Option.map, h1]

end Succ

section One
variable (σ : Fin 1 → Sig)

/-- A message to a row of one part, as a message to that part. -/
def unplaceOne : (Σ i, (σ i).M) → (σ 0).M
  | ⟨0, x⟩ => x

/-- An output of a row's one part, as the row's: its causes and subscriptions
    at index `0`, and its view as the view there. -/
def placeOne (o : Output (σ 0).C (σ 0).U (σ 0).V) :
    Output (Σ i, (σ i).C) (Σ i, (σ i).U) (∀ i, (σ i).V) :=
  ⟨o.caused.map (fun c => ⟨0, c⟩), o.subscriptions.map (fun u => ⟨0, u⟩),
   fun i => match i with
     | 0 => o.view⟩

/-- What a row of one part shows and holds is what its part shows and holds,
    at index `0`. -/
theorem row_shown_one (p : ∀ i, Part (σ i)) (s : ∀ i, (p i).State) :
    (row σ p).shown s = placeOne σ ((p 0).shown (s 0)) := by
  simp only [Machine.shown, placeOne, Output.mk.injEq, List.map_nil, true_and]
  refine ⟨by simp [row, List.finRange_succ], funext fun i => ?_⟩
  match i with
  | 0 => rfl

/-- A row of one part is that part, behind a pure renaming. -/
theorem row_one (p : ∀ i, Part (σ i)) :
    (row σ p).obs ≈ ((arr (Option.map (unplaceOne σ))).seq (p 0).obs).seq (arr (placeOne σ)) := by
  refine TraceEq.of_map (fun s => (((), s 0), ())) rfl ?_
  intro (s : ∀ i, (p i).State) x
  rcases x with _ | ⟨i, x⟩
  · exact ⟨row_shown_one σ p s, rfl⟩
  · match i, x with
    | 0, x =>
      have hu : ((row σ p).update s ⟨0, x⟩).1 0 = ((p 0).update (s 0) x).1 :=
        row_update_at σ p s 0 x
      have hs := row_shown_one σ p ((row σ p).update s ⟨0, x⟩).1
      rw [hu] at hs
      simp only [Machine.shown, placeOne, Output.mk.injEq] at hs
      refine ⟨?_, ?_⟩
      · simp only [Machine.obs, Machine.step, Mealy.Machine.seq, arr, Option.map, placeOne,
          Output.mk.injEq]
        exact ⟨rfl, hs.2⟩
      · simp only [Machine.obs, Machine.step, Mealy.Machine.seq, arr, Option.map, unplaceOne, hu]

end One

/-- A part of a row may be replaced by an equivalent one. -/
theorem row_congr {n : Nat} (σ : Fin n → Sig) (p q : ∀ i, Part (σ i))
    (h : ∀ i, p i ≈ q i) : row σ p ≈ row σ q := by
  induction n with
  | zero =>
    refine TraceEq.of_map (fun _ => fun i => i.elim0) (funext fun i => i.elim0) ?_
    intro s x
    rcases x with _ | ⟨i, x⟩
    · refine ⟨?_, funext fun i => i.elim0⟩
      simp only [Machine.obs, Machine.shown, row, List.finRange_zero, List.flatMap_nil]
      exact congrArg _ (funext fun i => i.elim0)
    · exact i.elim0
  | succ n ih =>
    exact (row_succ σ p).trans ((seq_congr (seq_congr (TraceEq.refl _)
      (pair_congr (h 0) (ih _ _ _ fun i => h i.succ))) (TraceEq.refl _)).trans
      (row_succ σ q).symm)

end Tea
