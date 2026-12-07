/-
A scratch check for `tea-view-inputs.md`; not part of the build.
Run from `docs/dev/mealy-kernel/` as `lake env lean docs/tea-view-inputs.Check.lean`.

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
