import Mealy.Machine
open Mealy Mealy.Machine

variable {E Msg : Type}

/-- A subscription's premise, and what it licenses. `P e` says `e` is an event
    of one of the machine's sources. If at every other event the machine gives
    nothing and keeps its state, then stepping it at its sources' events alone
    gives the same messages. -/
theorem run_filter (M : Machine E (List Msg)) (P : E → Bool)
    (h : ∀ s e, P e = false → M.step e s = ([], s)) (xs : List E) :
    (M.run xs).flatten = (M.run (xs.filter P)).flatten := by
  suffices ∀ (xs : List E) (s : M.State),
      (M.runFrom s xs).flatten = (M.runFrom s (xs.filter P)).flatten from this xs _
  intro xs
  induction xs with
  | nil => intro s; rfl
  | cons x xs ih =>
    intro s
    cases hP : P x with
    | false => simp [runFrom, List.filter, hP, h s x hP, ih]
    | true => simp [runFrom, List.filter, hP, ih]

#print axioms run_filter
