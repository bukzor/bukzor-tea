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
  sorry

/-- `each` of equivalent machines is equivalent. -/
theorem each_congr {M N : Machine I O} (h : M ≈ N) : M.each ≈ N.each := by
  sorry

/-- What `each M` gives at lists of inputs, joined, is what `M` gives at the
    lists joined. -/
theorem run_each (M : Machine I O) (xss : List (List I)) :
    (M.each.run xss).flatten = M.run xss.flatten := by
  sorry

/-- If at every event outside a set a machine gives nothing and keeps its
    state, then stepped at the events inside it alone it gives the same. -/
theorem run_filter (M : Machine I (List O)) (inside : I → Bool)
    (noop : ∀ s x, inside x = false → M.step x s = ([], s)) (xs : List I) :
    (M.run xs).flatten = (M.run (xs.filter inside)).flatten := by
  sorry

end Mealy.Machine
