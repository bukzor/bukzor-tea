import Mealy.Machine

/-! ## Subscriptions

A subscription is a mealy machine over events. `python/tea/machine.py`,
`python/tea/sampling.py`. -/

namespace Tea

/-- What the subscriptions of a type `U` are: each is a mealy machine over
    events `E` that gives messages `M`, from its first state, and names
    sources `S`. `python/tea/machine.py`, `Subscription`. -/
class Subscription (U : Type) (E M S : outParam Type) where
  /-- Its mealy machine, at its first state. -/
  machine : U → Mealy.Machine E (List M)
  /-- What it asks its host to give it. -/
  sources : U → List S
  /-- The sources it samples: of the events of each, its machine gives the
      same if it is given only the latest before each other event, so it
      cannot tell that a host left the rest out. One of an author's own
      samples none unless it says so. `python/tea/core/machine.py`,
      `Subscription.samples`. -/
  samples : U → List S := fun _ => []

/-- Whether an event is of a source, in no place or in any. -/
class Sources (E S : Type) where
  isOf : E → S → Bool

/-- Events that may be placed. `un i e` is `e` as the part at index `i` of a
    row is given it: `e` itself if it is in no place, what it places if it is
    at `i`, and nothing if it is at another index.
    `python/tea/par.py`, `Placing.step`. -/
class Places (E : Type) where
  un : Nat → E → Option E

/-- Each event of a class, as itself. `python/tea/machine.py`, `Each`. -/
def eachOf {E : Type} (C : E → Bool) : Mealy.Machine E (List E) :=
  Mealy.Machine.arr fun e => if C e then [e] else []

/-- A reading, and the event it was taken at. `python/tea/sampling.py`. -/
structure Sample (E : Type) where
  reading : E
  takenAt : E

/-- The latest event of the class `D`, taken at each event of the class `X`.
    It keeps each event of `D` as the latest; at any other event of `X` it
    gives the latest, if it has one; any other event changes nothing.
    `python/tea/sampling.py`, `Sampled`. -/
def sampled {E : Type} (D X : E → Bool) : Mealy.Machine E (List (Sample E)) :=
  ⟨Option E, none, fun e latest =>
    if D e then ([], some e)
    else if X e then
      (match latest with
        | some r => [⟨r, e⟩]
        | none => [], latest)
    else ([], latest)⟩

end Tea
