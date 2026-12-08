import Lean.Data.Json
import Tea.Machine
import Tea.Row
import Tea.Placed
import Tea.SubscriptionLaws

/-! ## The wire

`python/tea/record/wire.py`: how a value is written as JSON, for the kinds a
trace holds. An instance of a class is written as an object of one key, the
class's bare name, whose value is an object of its fields; a list as a list; a
class as an object of its bare name to `null`. Two values are the same when they are written the same
(`same`). -/

namespace TeaTrace
open Lean

/-- How a value of `α` is written. `wire.py`, `encode`. -/
class Wire (α : Type) where
  write : α → Json

namespace Wire

/-- An instance of the class `name`, with these fields. -/
def ofClass (name : String) (fields : List (String × Json)) : Json :=
  Json.mkObj [(name, Json.mkObj fields)]

/-- The class `name` itself, as a subscription names a source: its bare name,
    to `null`. -/
def aClass (name : String) : Json :=
  Json.mkObj [(name, Json.null)]

/-- The class and the fields of an instance, as `ofClass` writes it; or why
    `j` is none. -/
def toClass (j : Json) : Except String (String × Json) := do
  match (← j.getObj?).toList with
  | [(name, fields)] => return (name, fields)
  | _ => throw s!"{j.compress} is no instance: an instance is an object of one key"

/-- `value` in the place of the part at index `place` of its row.
    `python/tea/core/machine.py`, `Placed`. -/
def placed (place : Nat) (value : Json) : Json :=
  ofClass "Placed" [("place", place), ("value", value)]

end Wire

/-- Whether two values are written the same: `wire.py`, `same`. -/
def same (a b : Json) : Bool := a.compress == b.compress

instance {α : Type} [Wire α] : Wire (List α) := ⟨fun xs => Json.arr (xs.map Wire.write).toArray⟩

/-- Nothing is of the type `Empty`: a program that causes nothing. -/
instance : Wire Empty := ⟨Empty.elim⟩

/-- `python/tea/core/loop.py`, `Output`. -/
instance {C U V : Type} [Wire C] [Wire U] [Wire V] : Wire (Tea.Output C U V) :=
  ⟨fun o => Wire.ofClass "Output"
    [("caused", Wire.write o.caused), ("subscriptions", Wire.write o.subscriptions),
     ("view", Wire.write o.view)]⟩

/-- A value of either type is written as itself: Python's `A | B`. -/
instance {α β : Type} [Wire α] [Wire β] : Wire (α ⊕ β) :=
  ⟨fun | .inl a => Wire.write a | .inr b => Wire.write b⟩

/-- A value of part `i` of a row is `Placed(i, x)` (`Tea/Row.lean`). -/
instance {n : Nat} {M : Fin n → Type} [∀ i, Wire (M i)] : Wire (Σ i, M i) :=
  ⟨fun x => Wire.placed x.1 (Wire.write x.2)⟩

/-- `python/tea/core/sampling.py`, `Sample`. -/
instance {E : Type} [Wire E] : Wire (Tea.Sample E) :=
  ⟨fun s => Wire.ofClass "Sample" [("reading", Wire.write s.reading), ("at", Wire.write s.takenAt)]⟩

/-- An event given by `Each` as itself, or a `Sample` given by `Sampled`. -/
instance {E : Type} [Wire E] : Wire (Tea.BuiltinMsg E) :=
  ⟨fun
    | .event e => Wire.write e
    | .sample reading takenAt => Wire.write (Tea.Sample.mk reading takenAt)⟩

/-- `Each` and `Sampled`, of classes `K`, each written as a class is (`aClass`).
    `python/tea/core/machine.py`, `Each`; `python/tea/core/sampling.py`,
    `Sampled`. -/
instance {K E : Type} {holds : K → E → Bool} [Wire K] : Wire (Tea.Builtin holds) :=
  ⟨fun
    | .each c => Wire.ofClass "Each" [("source", Wire.write c)]
    | .sampled d x => Wire.ofClass "Sampled" [("source", Wire.write d), ("at", Wire.write x)]⟩

/-- A reading of the world's clock: `now`, in whole ms.
    `python/tea/core/clock.py`, `Time`. -/
structure Time where
  now : Int
  deriving DecidableEq

instance : Wire Time := ⟨fun t => Wire.ofClass "Time" [("now", t.now)]⟩

/-- The `Time` whose fields are `fields`. -/
def Time.ofFields (fields : Json) : Except String Time :=
  return ⟨← fields.getObjValAs? Int "now"⟩

/-- The program started: what every host gives a program first.
    `python/tea/core/started.py`, `Started`. -/
structure Started where
  deriving DecidableEq

instance : Wire Started := ⟨fun _ => Wire.ofClass "Started" []⟩

/-! ### A row's records

What a trace of a row (`Tea.row`, `Tea.pair`) holds beyond a part's: events in
places, and the subscriptions a row holds, each at its part's index. -/

/-- A subscription as a row holds it, at the index `place` of its part.
    `python/tea/core/par.py`, `InPlace`. -/
def Wire.inPlace (place : Nat) (subscription : Json) : Json :=
  Wire.ofClass "InPlace" [("place", place), ("subscription", subscription)]

export Tea (Placeable Unplaced)

end TeaTrace

namespace Tea
open Lean TeaTrace

/-- An event in no place is written as itself, one in a place as `Placed`. -/
def Placeable.write {E : Type} [Wire E] : Placeable E → Json
  | .unplaced e => Wire.write e
  | .placed i e => Wire.placed i e.write

/-- The event of a row that `j` writes, given how an event in no place is read;
    or why `j` writes none. -/
partial def Placeable.read {E : Type} (read : Json → Except String E) (j : Json) :
    Except String (Placeable E) := do
  match ← Wire.toClass j with
  | ("Placed", fields) =>
    return .placed (← fields.getObjValAs? Nat "place")
      (← Placeable.read read (← fields.getObjVal? "value"))
  | _ => return .unplaced (← read j)

end Tea

namespace TeaTrace
open Lean

instance {E : Type} [Wire E] : Wire (Placeable E) := ⟨Tea.Placeable.write⟩

/-- A part's subscription, held where events may be placed, is written as
    itself. -/
instance {U : Type} [Wire U] : Wire (Unplaced U) := ⟨fun u => Wire.write u.subscription⟩

end TeaTrace
