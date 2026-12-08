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

end Pair

end Tea
