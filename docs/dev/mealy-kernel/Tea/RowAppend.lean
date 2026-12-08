import Tea.RowLaws

/-! ## A row is the pair of two rows

The spec's law of rows is flattening: a row that holds a row at index `k` is
the row of all the parts, its places renamed. What gives it at any index: a row
of `n + m` parts is the pair of the row of its first `n` and the row of its
last `m`, behind a pure renaming of places. `row_succ` is the case of a first
row of one part. -/

namespace Tea

open Mealy.Machine (arr TraceEq)

/-- The places of a row of `n + m`, in order, are the first `n`'s, then the
    last `m`'s. -/
theorem finRange_add (n m : Nat) :
    List.finRange (n + m) =
      (List.finRange n).map (Fin.castAdd m) ++ (List.finRange m).map (Fin.natAdd n) := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2
    by_cases h : i < n
    · rw [List.getElem_append_left (by simp; omega)]
      simp
    · rw [List.getElem_append_right (by simp; omega)]
      simp [Fin.ext_iff]
      omega

/-- Index `i` of the first `n` and index `k` of the last `m` are two places. -/
theorem castAdd_ne_natAdd {n m : Nat} (i : Fin n) (k : Fin m) :
    Fin.castAdd m i ≠ Fin.natAdd n k := by
  simp [Fin.ext_iff]
  omega

/-- Two indexes of the first `n` are two places of the row of `n + m`. -/
theorem castAdd_ne_castAdd {n m : Nat} {i k : Fin n} (h : i ≠ k) :
    Fin.castAdd m i ≠ Fin.castAdd m k :=
  fun e => h (Fin.ext (by simpa [Fin.ext_iff] using e))

/-- Two indexes of the last `m` are two places of the row of `n + m`. -/
theorem natAdd_ne_natAdd {n m : Nat} {i k : Fin m} (h : i ≠ k) :
    Fin.natAdd n i ≠ Fin.natAdd n k :=
  fun e => h (Fin.ext (by simpa [Fin.ext_iff] using e))

section Append
variable {n m : Nat} (σ : Fin (n + m) → Sig)

/-- The types of the first `n` parts of a row of `n + m`. -/
abbrev Sig.front : Fin n → Sig := fun i => σ (Fin.castAdd m i)

/-- The types of the last `m` parts of a row of `n + m`. -/
abbrev Sig.back : Fin m → Sig := fun i => σ (Fin.natAdd n i)

/-- The types of the pair of the row of the first `n` parts and the row of the
    last `m`. -/
abbrev Sig.halves : Fin 2 → Sig := Sig.two (Sig.row (Sig.front σ)) (Sig.row (Sig.back σ))

/-- A message to a row of `n + m`, as a message to the pair of the row of its
    first `n` and the row of its last `m`: index `i < n` is index `i` of the
    first, index `n + i` is index `i` of the second. -/
def splitPlaceAppend : (Σ i, (σ i).M) → Σ j, (Sig.halves σ j).M
  | ⟨i, x⟩ =>
    Fin.addCases (motive := fun i => (σ i).M → Σ j, (Sig.halves σ j).M)
      (fun i x => ⟨0, ⟨i, x⟩⟩) (fun i x => ⟨1, ⟨i, x⟩⟩) i x

/-- A cause of the pair of the two rows, at its index in the row of `n + m`:
    index `i` of the first is `i`, index `i` of the second is `n + i`. -/
def joinCauseAppend : (Σ j, (Sig.halves σ j).C) → Σ i, (σ i).C
  | ⟨0, ⟨i, c⟩⟩ => ⟨Fin.castAdd m i, c⟩
  | ⟨1, ⟨i, c⟩⟩ => ⟨Fin.natAdd n i, c⟩

/-- A subscription of the pair of the two rows, at its index in the row of
    `n + m`: index `i` of the first is `i`, index `i` of the second is
    `n + i`. -/
def joinSubscriptionAppend : (Σ j, (Sig.halves σ j).U) → Σ i, (σ i).U
  | ⟨0, ⟨i, u⟩⟩ => ⟨Fin.castAdd m i, u⟩
  | ⟨1, ⟨i, u⟩⟩ => ⟨Fin.natAdd n i, u⟩

/-- An output of the pair of the two rows, as the row of `n + m`'s: its causes
    and subscriptions at their indexes in that row, and its two views as one
    view at each index. -/
def joinOutputAppend
    (o : Output (Σ j, (Sig.halves σ j).C) (Σ j, (Sig.halves σ j).U) (∀ j, (Sig.halves σ j).V)) :
    Output (Σ i, (σ i).C) (Σ i, (σ i).U) (∀ i, (σ i).V) :=
  ⟨o.caused.map (joinCauseAppend σ), o.subscriptions.map (joinSubscriptionAppend σ),
   fun i => Fin.addCases (motive := fun i => (σ i).V) (o.view 0) (o.view 1) i⟩

variable (p : ∀ i, Part (σ i))

/-- The pair of the row of a row's first `n` parts and the row of its last
    `m`. -/
abbrev frontAndBack : Machine (Σ j, (Sig.halves σ j).M) (Σ j, (Sig.halves σ j).C)
    (Σ j, (Sig.halves σ j).U) (∀ j, (Sig.halves σ j).V) :=
  pair (σ := Sig.row (Sig.front σ)) (τ := Sig.row (Sig.back σ))
    (row (Sig.front σ) fun i => p (Fin.castAdd m i))
    (row (Sig.back σ) fun i => p (Fin.natAdd n i))

/-- A row's state, as the state of the pair of the row of its first `n` parts
    and the row of its last `m`. -/
def splitStateAppend (s : ∀ i, (p i).State) : (frontAndBack σ p).State :=
  pairState (fun i => s (Fin.castAdd m i)) (fun i => s (Fin.natAdd n i))

/-- A row's first state is the pair's first state. -/
theorem splitStateAppend_init :
    splitStateAppend σ p (row σ p).init = (frontAndBack σ p).init :=
  funext fun j => match j with
    | 0 => rfl
    | 1 => rfl

/-- What a row's state shows and holds is what the pair's shows and holds, at
    the row's indexes. -/
theorem row_shown_append (s : ∀ i, (p i).State) :
    (row σ p).shown s =
      joinOutputAppend σ ((frontAndBack σ p).shown (splitStateAppend σ p s)) := by
  simp only [Machine.shown, joinOutputAppend, Output.mk.injEq, List.map_nil, true_and]
  refine ⟨?_, funext fun i => Fin.addCases (fun i => ?_) (fun i => ?_) i⟩
  · simp [row, frontAndBack, pair, splitStateAppend, pairState, List.finRange_succ,
      finRange_add, List.flatMap_map]
    erw [List.map_map, List.map_map, List.map_flatMap, List.map_flatMap]
    congr 1 <;> refine congrArg (List.flatMap · _) (funext fun i => ?_) <;>
      erw [List.map_map] <;> rfl
  · simp [row, frontAndBack, pair, splitStateAppend, pairState]
  · simp [row, frontAndBack, pair, splitStateAppend, pairState]

/-- A row's step at a message leaves the state the pair's step leaves at the
    message split, and causes what it causes, at the row's indexes. -/
theorem row_update_append (s : ∀ i, (p i).State) (x : Σ i, (σ i).M) :
    splitStateAppend σ p ((row σ p).update s x).1 =
        ((frontAndBack σ p).update (splitStateAppend σ p s) (splitPlaceAppend σ x)).1 ∧
      ((frontAndBack σ p).update (splitStateAppend σ p s) (splitPlaceAppend σ x)).2.map
          (joinCauseAppend σ) =
        ((row σ p).update s x).2 := by
  obtain ⟨i, x⟩ := x
  revert x
  refine Fin.addCases (fun i => ?_) (fun i => ?_) i <;> intro x <;>
    refine ⟨funext fun j => ?_, ?_⟩
  · match j with
    | 0 =>
      simp [splitStateAppend, pairState, frontAndBack, pair, row, upd, splitPlaceAppend]
      funext k
      by_cases h : i = k
      · subst h; simp [upd]
      · simp [upd, h, castAdd_ne_castAdd h]
    | 1 =>
      simp [splitStateAppend, pairState, frontAndBack, pair, row, upd, splitPlaceAppend]
      exact funext fun k => dite_eq_right (castAdd_ne_natAdd i k)
  · simp [frontAndBack, pair, row, splitPlaceAppend, splitStateAppend, pairState]
    erw [List.map_map, List.map_map]
    rfl
  · match j with
    | 0 =>
      simp [splitStateAppend, pairState, frontAndBack, pair, row, upd, splitPlaceAppend]
      exact funext fun k => dite_eq_right (castAdd_ne_natAdd k i).symm
    | 1 =>
      simp [splitStateAppend, pairState, frontAndBack, pair, row, upd, splitPlaceAppend]
      funext k
      by_cases h : i = k
      · subst h; simp [upd]
      · simp [upd, h, natAdd_ne_natAdd h]
  · simp [frontAndBack, pair, row, splitPlaceAppend, splitStateAppend, pairState]
    erw [List.map_map, List.map_map]
    rfl

/-- A row of `n + m` parts is the pair of the row of its first `n` and the row
    of its last `m`, behind a pure renaming of places before and after. -/
theorem row_append :
    (row σ p).obs ≈
      ((arr (Option.map (splitPlaceAppend σ))).seq (frontAndBack σ p).obs).seq
        (arr (joinOutputAppend σ)) := by
  refine TraceEq.of_map (fun s => (((), splitStateAppend σ p s), ()))
    (congrArg (fun t => (((), t), ())) (splitStateAppend_init σ p).symm) ?_
  intro (s : ∀ i, (p i).State) x
  rcases x with _ | x
  · exact ⟨row_shown_append σ p s, rfl⟩
  · obtain ⟨h1, h2⟩ := row_update_append σ p s x
    have hs := row_shown_append σ p ((row σ p).update s x).1
    rw [h1] at hs
    simp only [Machine.shown, joinOutputAppend, Output.mk.injEq] at hs
    refine ⟨?_, ?_⟩
    · simp only [Machine.obs, Machine.step, Mealy.Machine.seq, arr, Option.map,
        joinOutputAppend, Output.mk.injEq]
      exact ⟨h2.symm, hs.2⟩
    · simp only [Machine.obs, Machine.step, Mealy.Machine.seq, arr, Option.map, h1]

end Append

end Tea
