import Tea.Wire

namespace Tea.Canvas

/-! ## The pausable canvas

The program of `/spec/canvas/README.md`, typed. Its only route is `/key`, so a
message is a key; its level-input is the clock reading `now`, in whole
milliseconds; it sends no command, so its request and route types are
`Empty`. -/

inductive Key where
  | toggle | resume | step | help
  deriving DecidableEq, Repr

inductive Subscription where
  | frames
  deriving DecidableEq, Repr

structure State where
  /-- The clock reading at which the shader's time is zero. -/
  origin : Int
  /-- `none` while running; while paused, the clock reading the frame shows. -/
  frozen : Option Int
  /-- Whether the help overlay is open. -/
  help : Bool

/-- The uniforms the shader draws. -/
structure View where
  time : Int
  help : Bool
  deriving DecidableEq, Repr

/-- One frame at about 60 Hz, in milliseconds. -/
def stepMs : Int := 16

def update (s : State) (key : Key) (now : Int) : State :=
  match key, s.frozen with
  | .toggle, none   => { s with frozen := some now }
  | .toggle, some f => { s with origin := s.origin + now - f, frozen := none }
  | .resume, none   => s
  | .resume, some f => { s with origin := s.origin + now - f, frozen := none }
  | .step,   none   => { s with frozen := some (now + stepMs) }
  | .step,   some f => { s with frozen := some (f + stepMs) }
  | .help,   _      => { s with help := !s.help }

def program : Program Key Int Empty Empty Empty (List Subscription) View where
  State := State
  init := ({ origin := 0, frozen := some 0, help := false }, [])
  update := fun s key now => (update s key now, [])
  subscriptions := fun s _ => if s.frozen.isNone then [.frames] else []
  view := fun s now =>
    { time := s.frozen.getD now - s.origin, help := s.help }
  onReply := fun r _ => nomatch r

/-- `traces/hand-written.jsonl`'s table: each line's arrival and `now`, and its
    `S`, `view.time` and `help` columns, with no command sent on any line. -/
example :
    program.toMachine.run
      [ (none, 5000), (some .resume, 5000), (none, 5016), (none, 5033),
        (some .toggle, 5040), (none, 9000), (some .step, 9100),
        (some .help, 9200), (some .toggle, 10000), (none, 10016),
        (some .resume, 10020), (some .step, 10030), (some .help, 10040) ]
    = [ ([], [], ⟨0, false⟩), ([], [.frames], ⟨0, false⟩),
        ([], [.frames], ⟨16, false⟩), ([], [.frames], ⟨33, false⟩),
        ([], [], ⟨40, false⟩), ([], [], ⟨40, false⟩), ([], [], ⟨56, false⟩),
        ([], [], ⟨56, true⟩), ([], [.frames], ⟨56, true⟩),
        ([], [.frames], ⟨72, true⟩), ([], [.frames], ⟨76, true⟩),
        ([], [], ⟨102, true⟩), ([], [], ⟨102, false⟩) ] := by
  decide

/-- The same table through the spec's loop: its `S`, `view.time` and `help`
    columns as output, with `edge_out` empty on every line, and its `origin`,
    `frozen` and `help` columns as the state after each line. -/
example :
    let lines : List (Option (Arrival Key Empty) × Int) :=
      [ (none, 5000), (some (.dispatch .resume), 5000), (none, 5016),
        (none, 5033), (some (.dispatch .toggle), 5040), (none, 9000),
        (some (.dispatch .step), 9100), (some (.dispatch .help), 9200),
        (some (.dispatch .toggle), 10000), (none, 10016),
        (some (.dispatch .resume), 10020), (some (.dispatch .step), 10030),
        (some (.dispatch .help), 10040) ]
    (Loop.machine program).run lines
      = [ ⟨[], [], ⟨0, false⟩⟩, ⟨[], [.frames], ⟨0, false⟩⟩,
          ⟨[], [.frames], ⟨16, false⟩⟩, ⟨[], [.frames], ⟨33, false⟩⟩,
          ⟨[], [], ⟨40, false⟩⟩, ⟨[], [], ⟨40, false⟩⟩, ⟨[], [], ⟨56, false⟩⟩,
          ⟨[], [], ⟨56, true⟩⟩, ⟨[], [.frames], ⟨56, true⟩⟩,
          ⟨[], [.frames], ⟨72, true⟩⟩, ⟨[], [.frames], ⟨76, true⟩⟩,
          ⟨[], [], ⟨102, true⟩⟩, ⟨[], [], ⟨102, false⟩⟩ ]
    ∧ (Loop.states program lines).map
        (fun l => (l.state.origin, l.state.frozen, l.state.help))
      = [ (0, some 0, false), (5000, none, false), (5000, none, false),
          (5000, none, false), (5000, some 5040, false),
          (5000, some 5040, false), (5000, some 5056, false),
          (5000, some 5056, true), (9944, none, true), (9944, none, true),
          (9944, none, true), (9944, some 10046, true),
          (9944, some 10046, false) ] := by
  decide

/-- The canvas on the wire: it accepts `Msg("/key", command)` for its four
    commands and `{"now": n}` for any integer `n`, and nothing else. -/
def wire : Wire program where
  decodeMsg route value := match route, value.head with
    | "/key", .str "toggle" => some .toggle
    | "/key", .str "resume" => some .resume
    | "/key", .str "step" => some .step
    | "/key", .str "help" => some .help
    | _, _ => none
  decodeLevel level := match level.head with
    | .obj [("now", now)] => match now.head with
      | .int now => some now
      | _ => none
    | _ => none
  decodeOutcome route _ := nomatch route
  encodeReq req := nomatch req
  encodeRoute route := nomatch route
  encodeSubs subs := .list (subs.map fun .frames => .str "frames")
  encodeView view := .obj [("time", .int view.time), ("help", .bool view.help)]
  decodeMsg_reply route := nomatch route

end Tea.Canvas
