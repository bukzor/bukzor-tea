import Mealy.Machine

/-! ## Two derived forms for machines that give lists

`opt` adds an input at which nothing happens, and `each` steps a machine down a
list within one tick. Neither is a constructor of `Term`: they are functions on
the record. -/

namespace Mealy.Machine
variable {I O : Type}

/-- `M` with one more input, nothing, at which it gives nothing and keeps its
    state. -/
def opt (M : Machine I (List O)) : Machine (Option I) (List O) :=
  ⟨M.State, M.init, fun x s => match x with
    | none => ([], s)
    | some i => M.step i s⟩

/-- `M` stepped down a list of inputs from a state: the output at each, and the
    state it is left in. -/
def stepsFrom (M : Machine I O) : M.State → List I → List O × M.State
  | s, [] => ([], s)
  | s, x :: xs => ((M.step x s).1 :: (stepsFrom M (M.step x s).2 xs).1,
                   (stepsFrom M (M.step x s).2 xs).2)

/-- `M` stepped down a list of inputs within one tick: it gives the output at
    each. -/
def each (M : Machine I O) : Machine (List I) (List O) :=
  ⟨M.State, M.init, fun xs s => M.stepsFrom s xs⟩


/-- `opt` of equivalent machines is equivalent. -/
theorem opt_congr {M N : Machine I (List O)} (h : M ≈ N) : M.opt ≈ N.opt := by
  obtain ⟨R, h0, hS⟩ := (bisim_iff_traceEq _ _).2 h
  refine Bisim.sound ⟨R, h0, ?_⟩
  intro s t hst x
  cases x with
  | none => exact ⟨rfl, hst⟩
  | some i => exact hS s t hst i

/-- Stepped down the same list from related states of a bisimulation, two
    machines give the same outputs and end in related states. -/
theorem stepsFrom_of_bisim {M N : Machine I O} (R : M.State → N.State → Prop)
    (hR : ∀ sm sn, R sm sn → ∀ x,
      (M.step x sm).1 = (N.step x sn).1 ∧ R (M.step x sm).2 (N.step x sn).2) :
    ∀ xs sm sn, R sm sn →
      (M.stepsFrom sm xs).1 = (N.stepsFrom sn xs).1 ∧
      R (M.stepsFrom sm xs).2 (N.stepsFrom sn xs).2
  | [], _, _, h => ⟨rfl, h⟩
  | x :: xs, sm, sn, h => by
      have hx := hR sm sn h x
      have ih := stepsFrom_of_bisim R hR xs _ _ hx.2
      simp only [stepsFrom]
      rw [hx.1, ih.1]
      exact ⟨rfl, ih.2⟩

/-- `each` of equivalent machines is equivalent. -/
theorem each_congr {M N : Machine I O} (h : M ≈ N) : M.each ≈ N.each := by
  obtain ⟨R, h0, hS⟩ := (bisim_iff_traceEq _ _).2 h
  exact Bisim.sound ⟨R, h0, fun s t hst xs => stepsFrom_of_bisim R hS xs s t hst⟩

/-- What `M` gives stepped down a list is what it gives run on that list. -/
theorem stepsFrom_fst (M : Machine I O) (s : M.State) (xs : List I) :
    (M.stepsFrom s xs).1 = M.runFrom s xs := by
  induction xs generalizing s with
  | nil => rfl
  | cons x xs ih => simp only [stepsFrom, runFrom]; rw [ih]

/-- Run on two lists joined, `M` gives what it gives on the first, then what it
    gives on the second from the state the first leaves it in. -/
theorem runFrom_append (M : Machine I O) (s : M.State) (xs ys : List I) :
    M.runFrom s (xs ++ ys) = M.runFrom s xs ++ M.runFrom (M.stepsFrom s xs).2 ys := by
  induction xs generalizing s with
  | nil => rfl
  | cons x xs ih => simp only [List.cons_append, runFrom, stepsFrom]; rw [ih]

/-- From any state, what `each M` gives at lists of inputs, joined, is what `M`
    gives at the lists joined. -/
theorem runFrom_each (M : Machine I O) (s : M.State) (xss : List (List I)) :
    (M.each.runFrom s xss).flatten = M.runFrom s xss.flatten := by
  induction xss generalizing s with
  | nil => rfl
  | cons xs xss ih =>
    simp only [runFrom, each, List.flatten_cons, runFrom_append, stepsFrom_fst]
    rw [← ih]
    rfl

/-- What `each M` gives at lists of inputs, joined, is what `M` gives at the
    lists joined. -/
theorem run_each (M : Machine I O) (xss : List (List I)) :
    (M.each.run xss).flatten = M.run xss.flatten :=
  runFrom_each M M.init xss

/-- From any state: if at every event outside a set a machine gives nothing
    and keeps its state, then stepped at the events inside it alone it gives the
    same. -/
theorem runFrom_filter (M : Machine I (List O)) (inside : I → Bool)
    (noop : ∀ s x, inside x = false → M.step x s = ([], s)) (s : M.State)
    (xs : List I) :
    (M.runFrom s xs).flatten = (M.runFrom s (xs.filter inside)).flatten := by
  induction xs generalizing s with
  | nil => rfl
  | cons x xs ih =>
    cases hx : inside x with
    | false => simp [runFrom, List.filter, hx, noop s x hx, ih]
    | true => simp [runFrom, List.filter, hx, ih]

/-- If at every event outside a set a machine gives nothing and keeps its
    state, then stepped at the events inside it alone it gives the same. -/
theorem run_filter (M : Machine I (List O)) (inside : I → Bool)
    (noop : ∀ s x, inside x = false → M.step x s = ([], s)) (xs : List I) :
    (M.run xs).flatten = (M.run (xs.filter inside)).flatten :=
  runFrom_filter M inside noop M.init xs

end Mealy.Machine
