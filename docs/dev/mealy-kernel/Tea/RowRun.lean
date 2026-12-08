import Tea.Row
import Tea.Run

/-! ## The run of a row

`python/tea/par_test.py`, `side_by_side` and
`it_is_its_parts_runs_side_by_side`: a row's run is its parts' runs, side by
side. -/

namespace Tea

variable {n : Nat} {E S : Type} [Places E] (σ : Fin n → Sig)
  [∀ i, DecidableEq (σ i).U] [∀ i, DecidableEq (σ i).M]
  [∀ i, Subscription (σ i).U E (σ i).M S]

/-- The output of a part of a row. -/
abbrev PartOutput (σ : Sig) := Output σ.C σ.U σ.V

/-- The output of a row. -/
abbrev RowOutput (σ : Fin n → Sig) :=
  Output (Σ i, (σ i).C) (Σ i, (σ i).U) (∀ i, (σ i).V)

/-- The latest output of part `i`, beside the others' latest, as the row gives
    it: what part `i` caused, at `i`; what each part holds, at its index, the
    parts in order; and each part's view. `python/tea/par_test.py`,
    `beside`. -/
def beside (i : Fin n) (latest : ∀ j, PartOutput (σ j)) : RowOutput σ :=
  ⟨(latest i).caused.map fun c => ⟨i, c⟩,
   (List.finRange n).flatMap fun j => (latest j).subscriptions.map fun u => ⟨j, u⟩,
   fun j => (latest j).view⟩

/-- The runs of a row's parts, and each part's latest output. -/
structure Beside (p : ∀ i, Part (σ i)) where
  runs : ∀ i, (Run (p i) : Mealy.Machine E (List (PartOutput (σ i)))).State
  latest : ∀ i, PartOutput (σ i)

/-- Part `i`'s outputs at an event, each in turn made its latest and given
    beside the others' latest. -/
def givenBeside (i : Fin n) (outputs : List (PartOutput (σ i)))
    (latest : ∀ j, PartOutput (σ j)) :
    (∀ j, PartOutput (σ j)) × List (RowOutput σ) :=
  outputs.foldl (fun acc o => (upd acc.1 i o, acc.2 ++ [beside σ i (upd acc.1 i o)]))
    (latest, [])

/-- One part's share of an event: if the event is at its index or in no place,
    its run is stepped at it, as the event placed there, and its outputs are
    given beside the others' latest; if the event is at another index, nothing
    of it changes. -/
def shareOf (p : ∀ i, Part (σ i)) (e : E) (acc : Beside σ p × List (RowOutput σ))
    (i : Fin n) : Beside σ p × List (RowOutput σ) :=
  match Places.un i.val e with
  | none => acc
  | some e' =>
    let stepped := (Run (p i)).step e' (acc.1.runs i)
    let given := givenBeside σ i stepped.1 acc.1.latest
    (⟨upd acc.1.runs i stepped.2, given.1⟩, acc.2 ++ given.2)

/-- The runs of a row's parts, side by side, as one mealy machine over events:
    at an event, each part in order takes its share.
    `python/tea/par_test.py`, `side_by_side`. -/
def sideBySide (p : ∀ i, Part (σ i)) : Mealy.Machine E (List (RowOutput σ)) where
  State := Beside σ p
  init := ⟨fun i => (Run (p i)).init, fun i => (p i).first⟩
  step e st :=
    let after := (List.finRange n).foldl (shareOf σ p e) (st, [])
    (after.2, after.1)

omit [∀ i, DecidableEq (σ i).U] [∀ i, DecidableEq (σ i).M] in
/-- What a row first shows and holds is what its parts first show and hold,
    side by side. -/
theorem row_first (p : ∀ i, Part (σ i)) :
    (row σ p).first =
      ⟨[], (List.finRange n).flatMap fun j => ((p j).first).subscriptions.map fun u => ⟨j, u⟩,
       fun j => ((p j).first).view⟩ := rfl

/-- **The run of a row is its parts' runs, side by side.** PAR_RUN. -/
theorem Run_row (p : ∀ i, Part (σ i)) :
    (Run (row σ p) : Mealy.Machine E _) ≈ sideBySide σ p := by
  sorry

end Tea
