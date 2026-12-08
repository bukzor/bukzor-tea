/-
The check of `docs/tea-view-inputs.md`, built by `lake build` (library `Checks`).

A tea machine whose view names inputs: its view type is `V M`, a view that may
name messages of type `M`. `V` is a functor: `f <$> v` renames each input `v`
names by `f`, and changes nothing else (Elm's `Html.map`).
-/

/-- A tea machine with a view that names inputs. Causes and subscriptions are
    left out: they are placed already (`tea-par.md`). -/
structure TeaV (M : Type) (V : Type → Type) where
  State : Type
  init : State
  update : State → M → State
  view : State → V M

variable {M1 M2 : Type} {V1 V2 : Type → Type} [Functor V1] [Functor V2]

/-- Two side by side. The pair's message type is `M1 ⊕ M2`, so its view must
    name messages of that type: each part's view has to be mapped, or this
    definition does not type-check. Deleting either `<$>` is a type error. -/
def TeaV.par (a : TeaV M1 V1) (b : TeaV M2 V2) :
    TeaV (M1 ⊕ M2) (fun M => V1 M × V2 M) where
  State := a.State × b.State
  init := (a.init, b.init)
  update s m := match m with
    | .inl m => (a.update s.1 m, s.2)
    | .inr m => (s.1, b.update s.2 m)
  view s := (Sum.inl <$> a.view s.1, Sum.inr <$> b.view s.2)

/-- Whoever shows a view of kind `V` and gives an input it names: a drawer and
    the person clicking, as one choice. `natural` says it gives only what the
    view names, as named: renaming the inputs renames what is given. -/
structure Clicker (V : Type → Type) [Functor V] where
  pick : {M : Type} → V M → Option M
  natural : ∀ {M N : Type} (f : M → N) (v : V M), pick (f <$> v) = f <$> pick v

/-- Step a machine at what a clicker gives of its view, if anything. -/
def TeaV.click {M : Type} {V : Type → Type} [Functor V]
    (t : TeaV M V) (c : Clicker V) (s : t.State) : t.State :=
  match c.pick (t.view s) with
  | none => s
  | some m => t.update s m

/-- A click in the first part's view steps the first part as it would alone,
    and leaves the second where it was. -/
theorem click_first (a : TeaV M1 V1) (b : TeaV M2 V2) (c : Clicker V1)
    (s : a.State × b.State) :
    (match c.pick ((a.par b).view s).1 with
      | none => s
      | some m => (a.par b).update s m) = (a.click c s.1, s.2) := by
  show (match c.pick (Sum.inl <$> a.view s.1) with
      | none => s
      | some m => (a.par b).update s m) = _
  rw [c.natural]
  unfold TeaV.click
  cases c.pick (a.view s.1) <;> rfl

#print axioms click_first

/-! ### A row of any length -/

/-- A row of states `s`, with `x` at index `i`. -/
def TeaV.upd {n : Nat} {S : Fin n → Type} (s : ∀ i, S i) (i : Fin n) (x : S i) :
    ∀ j, S j :=
  fun j => if h : i = j then h ▸ x else s j

/-- `n` side by side, places as indexes. Its message is a part's message at its
    index, `Σ i, M i`, and its state is each part's at its index. Its view at
    index `i` is part `i`'s, with each input it names placed at `i`: leaving
    that renaming out is a type error, as in `TeaV.par`. -/
def TeaV.row {n : Nat} {M : Fin n → Type} {V : Fin n → Type → Type}
    [∀ i, Functor (V i)] (p : ∀ i, TeaV (M i) (V i)) :
    TeaV (Σ i, M i) (fun N => ∀ i, V i N) where
  State := ∀ i, (p i).State
  init := fun i => (p i).init
  update s m := TeaV.upd s m.1 ((p m.1).update (s m.1) m.2)
  view s := fun i => (fun m => (⟨i, m⟩ : Σ i, M i)) <$> (p i).view (s i)

/-- A click in the view of part `i` steps part `i` as it would alone. -/
theorem click_at {n : Nat} {M : Fin n → Type} {V : Fin n → Type → Type}
    [∀ i, Functor (V i)] (p : ∀ i, TeaV (M i) (V i)) (i : Fin n)
    (c : Clicker (V i)) (s : ∀ i, (p i).State) :
    (match c.pick ((TeaV.row p).view s i) with
      | none => s
      | some m => (TeaV.row p).update s m) i = (p i).click c (s i) := by
  show (match c.pick ((fun m => (⟨i, m⟩ : Σ i, M i)) <$> (p i).view (s i)) with
      | none => s
      | some m => (TeaV.row p).update s m) i = _
  rw [c.natural]
  unfold TeaV.click
  cases c.pick ((p i).view (s i)) with
  | none => rfl
  | some m => simp [TeaV.row, TeaV.upd]

/-- A click in the view of part `i` leaves every other part where it was. -/
theorem click_other {n : Nat} {M : Fin n → Type} {V : Fin n → Type → Type}
    [∀ i, Functor (V i)] (p : ∀ i, TeaV (M i) (V i)) {i j : Fin n} (h : j ≠ i)
    (c : Clicker (V i)) (s : ∀ i, (p i).State) :
    (match c.pick ((TeaV.row p).view s i) with
      | none => s
      | some m => (TeaV.row p).update s m) j = s j := by
  show (match c.pick ((fun m => (⟨i, m⟩ : Σ i, M i)) <$> (p i).view (s i)) with
      | none => s
      | some m => (TeaV.row p).update s m) j = _
  rw [c.natural]
  cases c.pick ((p i).view (s i)) with
  | none => rfl
  | some m => simp [TeaV.row, TeaV.upd, Ne.symm h]

#print axioms click_at
#print axioms click_other
