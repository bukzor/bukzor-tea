/-
A scratch check for `machine-parallel.md`; not part of the build.
Run from `docs/dev/mealy-kernel/` as `lake env lean machine-parallel.RowCheck.lean`.

A row of n tea machines, placed by index, against a pair of the first and the
row of the rest. The first half is `docs/tea-par.md`'s appendix, unchanged.
-/
import Mealy.Machine
open Mealy Mealy.Machine

section Pair
variable {M C U V M1 C1 U1 V1 M2 C2 U2 V2 : Type}

/-- A tea machine: `python/tea/machine.py`, `Machine`. -/
structure TeaM (M C U V : Type) where
  State : Type
  init : State
  update : State → M → State × List C
  view : State → V
  subs : State → List U

abbrev Out (C U V : Type) := List C × List U × V

/-- The loop's `step`, with one more input, "no message", which shows the
    levels and changes nothing. -/
def TeaM.lift (T : TeaM M C U V) : Machine (Option M) (Out C U V) :=
  ⟨T.State, T.init, fun x s => match x with
    | none => (([], T.subs s, T.view s), s)
    | some m => (((T.update s m).2, T.subs (T.update s m).1, T.view (T.update s m).1),
                 (T.update s m).1)⟩

/-- The pair, its places a sum: `.inl` is `First`, `.inr` is `Second`. -/
def TeaM.par (a : TeaM M1 C1 U1 V1) (b : TeaM M2 C2 U2 V2) :
    TeaM (M1 ⊕ M2) (C1 ⊕ C2) (U1 ⊕ U2) (V1 × V2) where
  State := a.State × b.State
  init := (a.init, b.init)
  update s m := match m with
    | .inl m => (((a.update s.1 m).1, s.2), (a.update s.1 m).2.map .inl)
    | .inr m => ((s.1, (b.update s.2 m).1), (b.update s.2 m).2.map .inr)
  view s := (a.view s.1, b.view s.2)
  subs s := (a.subs s.1).map .inl ++ (b.subs s.2).map .inr

def inj : Option (M1 ⊕ M2) → Option M1 × Option M2
  | none => (none, none)
  | some (.inl m) => (some m, none)
  | some (.inr m) => (none, some m)

def merge : Out C1 U1 V1 × Out C2 U2 V2 → Out (C1 ⊕ C2) (U1 ⊕ U2) (V1 × V2)
  | ((c1, u1, v1), (c2, u2, v2)) =>
    (c1.map .inl ++ c2.map .inr, u1.map .inl ++ u2.map .inr, (v1, v2))

theorem par_is_par (a : TeaM M1 C1 U1 V1) (b : TeaM M2 C2 U2 V2) :
    (a.par b).lift ≈ ((arr inj).seq (a.lift.par b.lift)).seq (arr merge) :=
  TraceEq.of_map (fun s => (((), s), ())) rfl (by
    intro (s : a.State × b.State) x
    obtain ⟨s1, s2⟩ := s
    match x with
    | none => simp [TeaM.lift, TeaM.par, Machine.seq, Machine.par, arr, inj, merge]
    | some (.inl m) => simp [TeaM.lift, TeaM.par, Machine.seq, Machine.par, arr, inj, merge]
    | some (.inr m) => simp [TeaM.lift, TeaM.par, Machine.seq, Machine.par, arr, inj, merge])

theorem tea_par_congr {a a' : TeaM M1 C1 U1 V1} {b b' : TeaM M2 C2 U2 V2}
    (ha : a.lift ≈ a'.lift) (hb : b.lift ≈ b'.lift) : (a.par b).lift ≈ (a'.par b').lift :=
  ((par_is_par a b).trans
    (seq_congr (seq_congr (TraceEq.refl _) (par_congr ha hb)) (TraceEq.refl _))).trans
    (par_is_par a' b').symm

end Pair

/-! ## The row -/

/-- The four types of one part. -/
structure Sig where
  M : Type
  C : Type
  U : Type
  V : Type

abbrev Part (σ : Sig) := TeaM σ.M σ.C σ.U σ.V

/-- `s`, with `x` at `i`. -/
def upd {n : Nat} {S : Fin n → Type} (s : ∀ i, S i) (i : Fin n) (x : S i) : ∀ j, S j :=
  fun j => if h : i = j then h ▸ x else s j

/-- A row of `n` parts, flat. A value placed is a pair of an index and the
    value, `⟨i, x⟩` (the Python's `At(i, x)`). Its state and view hold each
    part's at its index; a message at `i` steps part `i` alone; it holds each
    part's subscriptions at that part's index, the parts in order. -/
def row {n : Nat} (σ : Fin n → Sig) (p : ∀ i, Part (σ i)) :
    TeaM (Σ i, (σ i).M) (Σ i, (σ i).C) (Σ i, (σ i).U) (∀ i, (σ i).V) where
  State := ∀ i, (p i).State
  init := fun i => (p i).init
  update s m :=
    (upd s m.1 ((p m.1).update (s m.1) m.2).1,
     ((p m.1).update (s m.1) m.2).2.map (fun c => ⟨m.1, c⟩))
  view s := fun i => (p i).view (s i)
  subs s := (List.finRange n).flatMap fun i => ((p i).subs (s i)).map (fun u => ⟨i, u⟩)

/-! ### The renaming between a row's places and a tree's -/

/-- A place of a row of `n + 1`, as a place of the pair of its first part and
    the row of the rest: index 0 is `First`; index `i + 1` is `Second`, at `i`. -/
def split {n : Nat} {F : Fin (n + 1) → Type} : (Σ i, F i) → F 0 ⊕ (Σ i : Fin n, F i.succ)
  | ⟨i, x⟩ =>
    Fin.cases (motive := fun i => F i → F 0 ⊕ (Σ i : Fin n, F i.succ))
      (fun x => .inl x) (fun i x => .inr ⟨i, x⟩) i x

/-- The other way. -/
def join {n : Nat} {F : Fin (n + 1) → Type} : F 0 ⊕ (Σ i : Fin n, F i.succ) → Σ i, F i
  | .inl x => ⟨0, x⟩
  | .inr ⟨i, x⟩ => ⟨i.succ, x⟩

/-- What a row holds at each index, from the first's and the rest's. -/
def consV {n : Nat} {F : Fin (n + 1) → Type} (x : F 0) (f : ∀ i : Fin n, F i.succ) : ∀ i, F i :=
  fun i => Fin.cases (motive := F) x f i

/-- An output of the pair, with its places renamed to the row's. -/
def post {n : Nat} {FC FU FV : Fin (n + 1) → Type} :
    Out (FC 0 ⊕ (Σ i : Fin n, FC i.succ)) (FU 0 ⊕ (Σ i : Fin n, FU i.succ))
        (FV 0 × (∀ i : Fin n, FV i.succ)) →
    Out (Σ i, FC i) (Σ i, FU i) (∀ i, FV i)
  | (c, u, v) => (c.map join, u.map join, consV v.1 v.2)

/-! ### Lemmas for the proofs -/

theorem upd_same {n : Nat} {S : Fin n → Type} (s : ∀ i, S i) (i : Fin n) (x : S i) :
    upd s i x i = x := by simp [upd]

theorem upd_ne {n : Nat} {S : Fin n → Type} (s : ∀ i, S i) {i j : Fin n} (x : S i)
    (h : i ≠ j) : upd s i x j = s j := by simp [upd, h]

/-- Setting the first index leaves the rest. -/
theorem upd_zero_rest {n : Nat} {S : Fin (n + 1) → Type} (s : ∀ i, S i) (x : S 0) :
    (fun j : Fin n => upd s 0 x j.succ) = fun j : Fin n => s j.succ :=
  funext fun j : Fin n => upd_ne s x (Fin.succ_ne_zero j).symm

/-- Setting index `i + 1` is setting index `i` of the rest. -/
theorem upd_succ_rest {n : Nat} {S : Fin (n + 1) → Type} (s : ∀ i, S i) (i : Fin n)
    (x : S i.succ) :
    (fun j : Fin n => upd s i.succ x j.succ) = upd (S := fun j => S j.succ) (fun j => s j.succ) i x := by
  funext j
  by_cases h : i = j
  · subst h; simp [upd]
  · simp [upd, h]

/-- A row's subscriptions are the pair's, renamed. -/
theorem row_subs_succ {n : Nat} (σ : Fin (n + 1) → Sig) (p : ∀ i, Part (σ i))
    (s : ∀ i, (p i).State) :
    (row σ p).subs s =
      (((p 0).par (row (fun i : Fin n => σ i.succ) (fun i => p i.succ))).subs
        (s 0, fun i => s i.succ)).map join := by
  simp only [row, TeaM.par, List.finRange_succ, List.flatMap_cons, List.flatMap_map,
    List.map_append, List.map_map, List.map_flatMap]
  rfl

/-- A row's view is the pair's, renamed. -/
theorem row_view_succ {n : Nat} (σ : Fin (n + 1) → Sig) (p : ∀ i, Part (σ i))
    (s : ∀ i, (p i).State) :
    (row σ p).view s =
      consV (F := fun i => (σ i).V) ((p 0).view (s 0))
        ((row (fun i : Fin n => σ i.succ) (fun i => p i.succ)).view (fun i => s i.succ)) := by
  funext i
  refine Fin.cases ?_ (fun i => ?_) i <;> rfl

/-- A row's step on a message is the pair's on the message renamed: the same
    next state, split, and the same commands, renamed back. -/
theorem row_update_succ {n : Nat} (σ : Fin (n + 1) → Sig) (p : ∀ i, Part (σ i))
    (s : ∀ i, (p i).State) (m : Σ i, (σ i).M) :
    (((p 0).par (row (fun i : Fin n => σ i.succ) (fun i => p i.succ))).update
        (s 0, fun i => s i.succ) (split (F := fun i => (σ i).M) m)).1 =
      ((((row σ p).update s m).1 0, fun i : Fin n => ((row σ p).update s m).1 i.succ) :
        (p 0).State × ∀ i : Fin n, (p i.succ).State) ∧
    (((p 0).par (row (fun i : Fin n => σ i.succ) (fun i => p i.succ))).update
        (s 0, fun i => s i.succ) (split (F := fun i => (σ i).M) m)).2.map join =
      ((row σ p).update s m).2 := by
  obtain ⟨i, x⟩ := m
  revert x
  refine Fin.cases ?_ (fun i => ?_) i <;> intro x
  · simp only [split, Fin.cases_zero, TeaM.par, row, List.map_map]
    rw [upd_same, upd_zero_rest]
    exact ⟨rfl, rfl⟩
  · simp only [split, Fin.cases_succ, TeaM.par, row, List.map_map]
    rw [upd_ne s _ (Fin.succ_ne_zero i), upd_succ_rest]
    exact ⟨rfl, rfl⟩

/-- **The law.** A row of `n + 1` parts is the pair of its first part and the
    row of the rest, behind a pure renaming of places before and after. -/
theorem row_succ {n : Nat} (σ : Fin (n + 1) → Sig) (p : ∀ i, Part (σ i)) :
    (row σ p).lift ≈
      ((arr (Option.map (split (F := fun i => (σ i).M)))).seq
        ((p 0).par (row (fun i : Fin n => σ i.succ) (fun i => p i.succ))).lift).seq
        (arr (post (FC := fun i => (σ i).C) (FU := fun i => (σ i).U) (FV := fun i => (σ i).V))) := by
  refine TraceEq.of_map (fun s => (((), (s 0, fun i => s i.succ)), ())) rfl ?_
  intro (s : ∀ i, (p i).State) x
  rcases x with _ | m
  · simp only [TeaM.lift, Machine.seq, arr, Option.map, post]
    rw [row_subs_succ σ p s, row_view_succ σ p s]
    exact ⟨rfl, trivial⟩
  · obtain ⟨h1, h2⟩ := row_update_succ σ p s m
    simp only [TeaM.lift, Machine.seq, arr, Option.map, post]
    rw [h1, h2, row_subs_succ σ p ((row σ p).update s m).1,
      row_view_succ σ p ((row σ p).update s m).1]
    exact ⟨rfl, rfl⟩

/-- A row of one part is that part, behind a renaming: `⟨0, x⟩` is `x`. -/
theorem row_one (σ : Fin 1 → Sig) (p : ∀ i, Part (σ i)) :
    (row σ p).lift ≈
      ((arr (Option.map (fun m : (Σ i, (σ i).M) =>
          match m with | ⟨0, x⟩ => x))).seq (p 0).lift).seq
        (arr (fun o : Out (σ 0).C (σ 0).U (σ 0).V =>
          ((o.1.map (fun c => (⟨0, c⟩ : Σ i, (σ i).C)),
            o.2.1.map (fun u => (⟨0, u⟩ : Σ i, (σ i).U)),
            fun i => match i with | 0 => o.2.2) : Out (Σ i, (σ i).C) (Σ i, (σ i).U) (∀ i, (σ i).V)))) := by
  have hsubs : ∀ t : (∀ i, (p i).State),
      (row σ p).subs t = ((p 0).subs (t 0)).map (fun u => (⟨0, u⟩ : Σ i, (σ i).U)) := by
    intro t
    simp [row, List.finRange_succ]
  have hview : ∀ t : (∀ i, (p i).State),
      (row σ p).view t = fun i => match i with | 0 => (p 0).view (t 0) := by
    intro t
    funext i
    refine Fin.cases ?_ (fun i => i.elim0) i
    rfl
  refine TraceEq.of_map (fun s => (((), s 0), ())) rfl ?_
  intro (s : ∀ i, (p i).State) x
  rcases x with _ | ⟨i, x⟩
  · simp only [TeaM.lift, Machine.seq, arr, Option.map]
    rw [hsubs s, hview s]
    exact ⟨rfl, trivial⟩
  · revert x
    refine Fin.cases ?_ (fun i => i.elim0) i
    intro x
    have hu : ((row σ p).update s ⟨0, x⟩).1 0 = ((p 0).update (s 0) x).1 :=
      upd_same (S := fun i => (p i).State) s 0 ((p 0).update (s 0) x).1
    simp only [TeaM.lift, Machine.seq, arr, Option.map]
    rw [hsubs ((row σ p).update s ⟨0, x⟩).1, hview ((row σ p).update s ⟨0, x⟩).1, hu]
    exact ⟨rfl, rfl⟩

/-- **Congruence of a row.** A part may be replaced by an equivalent one. -/
theorem row_congr {n : Nat} (σ : Fin n → Sig) (p q : ∀ i, Part (σ i))
    (h : ∀ i, (p i).lift ≈ (q i).lift) : (row σ p).lift ≈ (row σ q).lift := by
  induction n with
  | zero =>
    -- No part: one state, no message, and nothing to show but empty lists.
    refine TraceEq.of_map (fun _ => fun i => i.elim0) (funext fun i => i.elim0) ?_
    intro s x
    rcases x with _ | ⟨i, x⟩
    · refine ⟨?_, funext fun i => i.elim0⟩
      simp only [TeaM.lift, row, List.finRange_zero, List.flatMap_nil]
      exact Prod.ext rfl (Prod.ext rfl (funext fun i => i.elim0))
    · exact i.elim0
  | succ n ih =>
    exact (row_succ σ p).trans ((seq_congr (seq_congr (TraceEq.refl _)
      (tea_par_congr (h 0) (ih _ _ _ fun i => h i.succ))) (TraceEq.refl _)).trans
      (row_succ σ q).symm)

#print axioms row_succ
#print axioms row_one
#print axioms row_congr
