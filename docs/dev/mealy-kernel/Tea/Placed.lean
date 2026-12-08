import Mealy.Each
import Tea.Machine
import Tea.Subscription

/-! ## Events in places

`python/tea/core/machine.py`, `Placed`: an event of a row may be in the place
of one of its parts; and a subscription that is not a row's own takes no event
in a place. -/

namespace Tea

/-- An event of a row that may be placed: `e` in no place, or `Placed(i, e)`,
    `e` in the place of the part at index `i`, to any depth.
    `python/tea/core/machine.py`, `Placed`. -/
inductive Placeable (E : Type) where
  | unplaced (e : E)
  | placed (i : Nat) (e : Placeable E)
  deriving DecidableEq

/-- A part at index `i` is given an event in no place as itself, an event at
    `i` as what it places, and one at another index not at all.
    `python/tea/core/par.py`, `Placing.step`. -/
instance {E : Type} : Places (Placeable E) where
  un i
    | .unplaced e => some (.unplaced e)
    | .placed j e => if i = j then some e else none

/-- A subscription of events `E`, held by a part of a row whose events may be
    placed. An event in no place gives it what it gives; an event in a place,
    nothing: `Each` and `Sampled` do nothing at a `Placed` (`isinstance`). A
    row holds it `InPlace`, which hands it the event its place holds. -/
structure Unplaced (U : Type) where
  subscription : U
  deriving DecidableEq

/-- Its machine is its subscription's, stepped at each event in no place. -/
instance {U E M S : Type} [Subscription U E M S] :
    Subscription (Unplaced U) (Placeable E) M S where
  machine u :=
    (Mealy.Machine.arr fun (e : Placeable E) => match e with
      | .unplaced e => some e
      | .placed _ _ => none).seq (Subscription.machine (E := E) u.subscription).opt
  sources u := Subscription.sources (E := E) (M := M) u.subscription
  samples u := Subscription.samples (E := E) (M := M) u.subscription

/-- A program as a part of a row whose events may be placed. -/
def Unplaced.part {M C U V : Type} (P : Machine M C U V) : Machine M C (Unplaced U) V :=
  { P with subscriptions := fun s => (P.subscriptions s).map (⟨·⟩) }

end Tea
