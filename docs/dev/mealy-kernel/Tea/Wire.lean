import Tea.Data
import Tea.Loop

namespace Tea

/-! ## The wire

What a typed program needs to meet `Data` and string routes, and the loop over
`Data` that results (`/spec/README.md`, "A program" and "The loop"). The loop is
`Loop.step` itself, run on a program whose types are all `Data`: the typed
program behind decoders and encoders. -/

/-- Decoders for what enters a typed program, encoders for what leaves it. -/
structure Wire {Msg Level Req Route Outcome Subs View : Type}
    (P : Program Msg Level Req Route Outcome Subs View) where
  /-- `Msg(route, value)` as the program's message, if it accepts it. -/
  decodeMsg : String → Data → Option Msg
  /-- The level-input, if the program accepts it. -/
  decodeLevel : Data → Option Level
  /-- The outcome a reply on `route` carries, if the route accepts it. -/
  decodeOutcome : Route → Data → Option Outcome
  encodeReq : Req → Data
  encodeRoute : Route → String
  encodeSubs : Subs → Data
  encodeView : View → Data
  /-- A reply is a message on its route (the spec's `Msg(reply, outcome)`), so
      decoding it as a message is decoding its outcome and applying
      `onReply`. -/
  decodeMsg_reply : ∀ route value,
    decodeMsg (encodeRoute route) value = (decodeOutcome route value).map (P.onReply route)

/-- The spec's `Program` with every type `Data` and every route a string. A
    message is a route and a value. -/
abbrev DataProgram := Program (String × Data) Data Data String Data Data Data

/-- What arrives on the wire. A reply's tag is any integer, as the trace format
    writes it. -/
inductive EdgeIn where
  | dispatch (route : String) (value : Data)
  | reply (tag : Int) (value : Data)
  deriving DecidableEq

/-- The loop's arrival. A reply with a negative tag cannot match a sent command,
    so it is dropped: the same as no arrival. -/
def EdgeIn.arrival : EdgeIn → Option (Arrival (String × Data) Data)
  | .dispatch route value => some (.dispatch (route, value))
  | .reply tag value => if 0 ≤ tag then some (.reply tag.toNat value) else none

/-- A sent command as the trace writes it: `{"tag", "reply", "request"}`. -/
def Sent.toData (s : Sent Data String) : Data :=
  .obj [("tag", .int s.tag), ("reply", s.reply.elim .null .str),
        ("request", s.request)]

namespace Wire

variable {Msg Level Req Route Outcome Subs View : Type}
  {P : Program Msg Level Req Route Outcome Subs View}

def encodeCmd (W : Wire P) (c : Cmd Req Route) : Cmd Data String :=
  ⟨W.encodeReq c.request, c.reply.map W.encodeRoute⟩

/-- The typed program over `Data`. A message or level-input it does not accept
    leaves the state and sends nothing, as the spec says; the level-outputs of a
    level-input it does not accept are `null`, which the spec leaves open. -/
def program (W : Wire P) : DataProgram where
  State := P.State
  init := (P.init.1, P.init.2.map W.encodeCmd)
  update state msg level :=
    match W.decodeMsg msg.1 msg.2, W.decodeLevel level with
    | some msg, some level =>
      let (state, cmds) := P.update state msg level
      (state, cmds.map W.encodeCmd)
    | _, _ => (state, [])
  subscriptions state level :=
    (W.decodeLevel level).elim .null fun level => W.encodeSubs (P.subscriptions state level)
  view state level :=
    (W.decodeLevel level).elim .null fun level => W.encodeView (P.view state level)
  onReply route value := (route, value)

/-- The loop over `Data`: `start` of the program over `Data`. -/
def start (W : Wire P) : Loop P.State Data String := Loop.start W.program

/-- One call of the loop over `Data`: `Loop.step` of the program over `Data`,
    given what arrived on the wire. -/
def step (W : Wire P) (loop : Loop P.State Data String) (edgeIn : Option EdgeIn)
    (level : Data) : Loop P.State Data String × Output Data String Data Data :=
  Loop.step W.program loop (edgeIn.bind EdgeIn.arrival) level

end Wire

end Tea
