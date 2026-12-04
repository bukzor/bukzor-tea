import Tea.Ports

namespace Tea

open Mealy

/-! ## A TEA program

The spec's "A program" (`/spec/README.md`), typed: messages, level-input,
requests, reply routes, outcomes and the two level-outputs are types of the
program's own, not `Data`. -/

/-- A request to an interpreter outside the program, with the route its outcome
    returns on, or `none` when no outcome is wanted. -/
structure Cmd (Req Route : Type) where
  request : Req
  reply : Option Route
  deriving DecidableEq, Repr

/-- The four parts of The Elm Architecture, each read with the level-input, and
    `onReply`, which says what message an outcome on a route becomes: the typed
    form of the spec's `Msg(reply, outcome)`.

    TEA proper is the case `Level = Unit`: a program that reads no level-input. -/
structure Program (Msg Level Req Route Outcome Subs View : Type) where
  State : Type
  init : State × List (Cmd Req Route)
  /-- The step function. -/
  update : State → Msg → Level → State × List (Cmd Req Route)
  /-- The level-output whose audience is the runtime. -/
  subscriptions : State → Level → Subs
  /-- The level-output whose audience is the world. -/
  view : State → Level → View
  onReply : Route → Outcome → Msg

namespace Program

variable {Msg Level Req Route Outcome Subs View : Type}

/-- The ports machine whose step function is `update` and whose level-outputs
    are exactly `subscriptions` and `view`. -/
def toPorts (P : Program Msg Level Req Route Outcome Subs View) :
    Ports Msg Level (Cmd Req Route) (Subs × View) where
  State := P.State
  init := P.init
  step := P.update
  view := fun state level => (P.subscriptions state level, P.view state level)

abbrev toMachine (P : Program Msg Level Req Route Outcome Subs View) :
    Machine (Option Msg × Level) (List (Cmd Req Route) × (Subs × View)) :=
  P.toPorts.toMachine

end Program

end Tea
