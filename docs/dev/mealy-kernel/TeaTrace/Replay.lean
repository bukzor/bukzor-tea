import TeaTrace.Wire

/-! ## Records, and replay

`python/tea/record/monitor.py`: a record is one call of a monitored machine.
`python/tea/record/trace.py`: a trace is records, one line of JSON each; and
replaying it runs a machine through the records and checks each against what
the machine gives. -/

namespace TeaTrace
open Lean

/-- One call of the machine monitored as `monitor`, as a line of a trace holds
    it. Its values stay as written: only the machine replayed reads its message.
    `monitor.py`, `Record`. -/
inductive Record where
  /-- `init` was called. -/
  | began (monitor : String)
  /-- `update` was given `message`, and caused `caused`. -/
  | updated (monitor : String) (message caused : Json)
  /-- `view` gave `view`. -/
  | showed (monitor : String) (view : Json)
  /-- `subscriptions` gave `subscriptions`. -/
  | held (monitor : String) (subscriptions : Json)

/-- The name of the monitor that wrote the record. -/
def Record.monitor : Record → String
  | .began m | .updated m .. | .showed m _ | .held m _ => m

/-- The record a line of JSON writes; or why it writes none.
    `trace.py`, `from_json`. -/
def Record.ofJson (j : Json) : Except String Record := do
  let (kind, fields) ← Wire.toClass j
  let monitor ← fields.getObjValAs? String "monitor"
  match kind with
  | "Began" => return .began monitor
  | "Updated" => return .updated monitor (← fields.getObjVal? "message") (← fields.getObjVal? "caused")
  | "Showed" => return .showed monitor (← fields.getObjVal? "view")
  | "Held" => return .held monitor (← fields.getObjVal? "subscriptions")
  | _ => throw s!"{kind} is no record"

/-- A tea machine's values as a trace holds them: how its message is read, and
    how its causes, subscriptions and view are written. -/
structure Wiring (M C U V : Type) where
  /-- The message an `Updated` record holds, read; or why it cannot be. -/
  message : Json → Except String M
  /-- A cause, as the wire writes it. -/
  cause : C → Json
  /-- A subscription, as the wire writes it. -/
  subscription : U → Json
  /-- A view, as the wire writes it. -/
  view : V → Json

/-- The wiring of a machine whose causes, subscriptions and views the wire
    writes, given how its message is read. -/
def Wiring.ofWire {M C U V : Type} [Wire C] [Wire U] [Wire V] (message : Json → Except String M) :
    Wiring M C U V :=
  ⟨message, Wire.write, Wire.write, Wire.write⟩

/-- A record the machine does not reproduce, at its line of the trace, and what
    the machine gave instead. `trace.py`, `Divergence`. -/
structure Divergence where
  line : Nat
  record : Json
  gave : Json

/-- What a replay checked: how many records, and those the machine did not
    reproduce. -/
structure Replayed where
  records : Nat
  divergences : List Divergence

/-- `trace.py`'s `replay`, of the lines of a trace. The machine is begun at
    each `Began`, and given each `Updated`'s message at the state it has
    reached; each record is checked at that state against what it caused,
    showed or held, compared as written (`same`). A divergence changes no
    state, so every record is checked. It fails, naming the line, at a line
    that is no record, at a message the machine cannot read, and at a record of
    a second monitor. -/
def replay {M C U V : Type} (P : Tea.Machine M C U V) (w : Wiring M C U V) (lines : Array String) :
    Except String Replayed := do
  let mut state := P.init
  let mut monitor : Option String := none
  let mut divergences : Array Divergence := #[]
  for h : i in [:lines.size] do
    let line := lines[i]
    let at_ := s!"line {i + 1}"
    let json ← (Json.parse line).mapError (s!"{at_}: " ++ ·)
    let record ← (Record.ofJson json).mapError (s!"{at_}: " ++ ·)
    if monitor.any (· != record.monitor) then
      throw s!"{at_}: a record of the monitor {record.monitor}, in a trace of {monitor.getD ""}"
    monitor := some record.monitor
    let check (recorded gave : Json) : Array Divergence :=
      if same gave recorded then #[] else #[⟨i + 1, json, gave⟩]
    match record with
    | .began _ => state := P.init
    | .updated _ message caused =>
      let m ← (w.message message).mapError (s!"{at_}: the message cannot be read: " ++ ·)
      let (next, gave) := P.update state m
      state := next
      divergences := divergences ++ check caused (Json.arr (gave.map w.cause).toArray)
    | .showed _ view => divergences := divergences ++ check view (w.view (P.view state))
    | .held _ subscriptions =>
      divergences := divergences ++
        check subscriptions (Json.arr ((P.subscriptions state).map w.subscription).toArray)
  return ⟨lines.size, divergences.toList⟩

end TeaTrace
