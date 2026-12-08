import Tea.Running
import TeaTrace.Replay

/-! ## The programs of `/spec/held-again/`

`python/tea/core/fixtures.py`: `HeldAgain` and `HeldAgainWithinAnEvent`, and
the events their traces hold. Each machine is beside the Python it transcribes.
The machine a trace replays is the program's run (`Tea.running`). -/

namespace TeaTrace.HeldAgain
open Lean

/-- The events of the traces of `/spec/held-again/`. -/
inductive Event where
  | time (t : Time)
  | started (s : Started)
  /-- `Tick(n)`: a numbered tick. -/
  | tick (n : Int)
  /-- `Position(x)`: a reading of a pointer, where it is. -/
  | position (x : Int)
  /-- `Poke()`: a poke, which carries nothing. -/
  | poke
  deriving DecidableEq

instance : Wire Event :=
  ⟨fun
    | .time t => Wire.write t
    | .started s => Wire.write s
    | .tick n => Wire.ofClass "Tick" [("n", n)]
    | .position x => Wire.ofClass "Position" [("x", x)]
    | .poke => Wire.ofClass "Poke" []⟩

/-- The event an instance on the wire writes; or why it is none of these. -/
def Event.read (j : Json) : Except String Event := do
  match ← Wire.toClass j with
  | ("Time", fields) => return .time (← Time.ofFields fields)
  | ("Started", _) => return .started ⟨⟩
  | ("Tick", fields) => return .tick (← fields.getObjValAs? Int "n")
  | ("Position", fields) => return .position (← fields.getObjValAs? Int "x")
  | ("Poke", _) => return .poke
  | (name, _) => throw s!"{name} is no event of these programs"

/-- The classes of events, each a source a subscription may name. -/
inductive Class where
  | time | started | tick | position | poke
  deriving DecidableEq

instance : Wire Class :=
  ⟨fun
    | .time => Wire.aClass "Time"
    | .started => Wire.aClass "Started"
    | .tick => Wire.aClass "Tick"
    | .position => Wire.aClass "Position"
    | .poke => Wire.aClass "Poke"⟩

/-- Whether the event `e` is of the class `c`: Python's `isinstance`. -/
def Class.holds : Class → Event → Bool
  | .time, .time _ | .started, .started _ | .tick, .tick _ | .position, .position _
  | .poke, .poke => true
  | _, _ => false

/-- `Each(c)` and `Sampled(d, at=x)`, of these classes. -/
abbrev Sub := Tea.Builtin Class.holds

/-- An event, given by `Each`, or a `Sample`, given by `Sampled`. -/
abbrev Msg := Tea.BuiltinMsg Event

/-- Whether a message is a position: `isinstance(m, Position)`. -/
def Msg.isPosition : Msg → Bool
  | .event (.position _) => true
  | _ => false

/-- ```python
    @dataclass(frozen=True)
    class HeldAgain(Machine[HeldAgainSeen, HeldAgainMessage, HeldAgainSeen]):
        def init(self) -> HeldAgainSeen:
            return ()
        def update(self, seen, message) -> Next[HeldAgainSeen]:
            return (*seen, message), ()
        def subscriptions(self, seen) -> Sequence[Subscription[HeldAgainMessage]]:
            positions = sum(isinstance(m, Position) for m in seen)
            sampled = () if positions % 2 else (Sampled(Tick, at=Poke),)
            return (Each(Position), *sampled)
        def view(self, seen) -> HeldAgainSeen:
            return seen
    ```
    It holds each position; and the latest tick at each poke while it has been
    given an even number of positions. Its view is every message it was
    given. -/
def heldAgain : Tea.Machine Msg Empty Sub (List Msg) where
  State := List Msg
  init := []
  update seen message := (seen ++ [message], [])
  subscriptions seen :=
    let positions := (seen.filter Msg.isPosition).length
    let sampled : List Sub := if positions % 2 = 1 then [] else [.sampled .tick .poke]
    .each .position :: sampled
  view seen := seen

/-- ```python
    @dataclass(frozen=True)
    class HeldAgainWithinAnEvent(Machine[...]):
        def init(self) -> HeldAgainWithinSeen:
            return ()
        def update(self, seen, message) -> Next[HeldAgainWithinSeen]:
            return (*seen, message), ()
        def subscriptions(self, seen) -> Sequence[Subscription[...]]:
            at_positions = (Each(Position), Sampled(Tick, at=Position))
            if seen and isinstance(seen[-1], Position):
                return at_positions
            else:
                return (*at_positions, Sampled(Tick, at=Poke))
        def view(self, seen) -> HeldAgainWithinSeen:
            return seen
    ```
    It holds each position, and the latest tick at each position; and the
    latest tick at each poke, but not just after a position. Its view is every
    message it was given. -/
def heldAgainWithinAnEvent : Tea.Machine Msg Empty Sub (List Msg) where
  State := List Msg
  init := []
  update seen message := (seen ++ [message], [])
  subscriptions seen :=
    let atPositions : List Sub := [.each .position, .sampled .tick .position]
    if seen.getLast?.any Msg.isPosition then atPositions
    else atPositions ++ [.sampled .tick .poke]
  view seen := seen

/-- The run of a program of these events, as the machine its traces replay:
    what `traces.py` monitors is `Running(program)`. -/
abbrev running (P : Tea.Machine Msg Empty Sub (List Msg)) :
    Tea.Machine Event (Tea.Output Empty Sub (List Msg)) Sub (List Msg) :=
  Tea.running (E := Event) (S := Class) P

/-- How a trace of such a run is read and written. -/
def wiring : Wiring Event (Tea.Output Empty Sub (List Msg)) Sub (List Msg) :=
  .ofWire Event.read

end TeaTrace.HeldAgain
