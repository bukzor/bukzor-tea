import Tea.Program

namespace Tea

open Mealy

/-! ## The loop

The spec's "The loop" and "The loop as a `Machine`" (`/spec/README.md`), typed
as `Program` is: an arrival carries a program's own message or outcome, a sent
command its own request and route. A tag is a `Nat`, counting from 0. -/

/-- Something from outside the loop. The spec's third case, `None`, is the
    `none` of `Option Arrival`, the machine's edge-input. -/
inductive Arrival (Msg Outcome : Type) where
  /-- A message from outside: a key adapter, a subscription's source. -/
  | dispatch (msg : Msg)
  /-- The outcome of the command that left with this tag. -/
  | reply (tag : Nat) (value : Outcome)
  deriving DecidableEq, Repr

/-- A command as it leaves the loop. -/
structure Sent (Req Route : Type) where
  tag : Nat
  reply : Option Route
  request : Req
  deriving DecidableEq, Repr

/-- One tick's output: the commands it sent, and both level-outputs. -/
structure Output (Req Route Subs View : Type) where
  edgeOut : List (Sent Req Route)
  subscriptions : Subs
  view : View
  deriving DecidableEq, Repr

structure Loop (State Req Route : Type) where
  state : State
  /-- `init`'s commands, until the first step sends them. -/
  unsent : List (Cmd Req Route)
  /-- How many commands have been sent. -/
  nextTag : Nat
  /-- Tag and reply route, per command still owed an outcome, in the order
      sent. A tag appears at most once. -/
  pending : List (Nat × Route)

namespace Loop

variable {Msg Level Req Route Outcome Subs View : Type}

def start (P : Program Msg Level Req Route Outcome Subs View) :
    Loop P.State Req Route :=
  { state := P.init.1, unsent := P.init.2, nextTag := 0, pending := [] }

/-- The spec's `step`, its four steps in order. -/
def step (P : Program Msg Level Req Route Outcome Subs View)
    (loop : Loop P.State Req Route) (arrival : Option (Arrival Msg Outcome))
    (level : Level) :
    Loop P.State Req Route × Output Req Route Subs View :=
  -- 1. Resolve: the arrival becomes at most one message.
  let (msg, pending) : Option Msg × List (Nat × Route) := match arrival with
    | none => (none, loop.pending)
    | some (.dispatch msg) => (some msg, loop.pending)
    | some (.reply tag value) => match loop.pending.lookup tag with
      | some route => (some (P.onReply route value),
                       loop.pending.filter (·.1 != tag))
      | none => (none, loop.pending)
  -- 2. Update: `update` is called only given a message.
  let (state, cmds) := match msg with
    | some msg => P.update loop.state msg level
    | none => (loop.state, [])
  -- 3. Send: `unsent`, then `cmds`, each taking the next tag.
  let edgeOut := ((loop.unsent ++ cmds).zipIdx loop.nextTag).map
    fun (cmd, tag) => { tag, reply := cmd.reply, request := cmd.request }
  let pending := pending ++ edgeOut.filterMap fun s => s.reply.map (s.tag, ·)
  let nextTag := loop.nextTag + edgeOut.length
  -- 4. View: from step 2's state and this call's level-input.
  ({ state, unsent := [], nextTag, pending },
   { edgeOut,
     subscriptions := P.subscriptions state level,
     view := P.view state level })

/-- The loop as a `Machine`: an arrival or nothing, beside the level-input, in;
    `Output` out; `Loop` its state, `start` its initial state. -/
def machine (P : Program Msg Level Req Route Outcome Subs View) :
    Machine (Option (Arrival Msg Outcome) × Level) (Output Req Route Subs View) where
  State := Loop P.State Req Route
  init := start P
  step := fun (arrival, level) loop =>
    let (loop', out) := step P loop arrival level
    (out, loop')

/-- The `Loop` after each tick of `(machine P).run xs`: the state its outputs
    do not show. -/
def states (P : Program Msg Level Req Route Outcome Subs View)
    (xs : List (Option (Arrival Msg Outcome) × Level)) :
    List (Loop P.State Req Route) :=
  (xs.scanl (fun loop (arrival, level) => (step P loop arrival level).1)
    (start P)).tail

end Loop

end Tea
