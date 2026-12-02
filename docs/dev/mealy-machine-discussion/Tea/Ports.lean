import Mealy.Machine

namespace Tea

open Mealy

/-! ## Ports

The spec's first depth (`/spec/README.md`, "The loop as a `Machine`"): a state
machine with one edge-input `Msg`, one level-input `Level`, edge-outputs `Cmd`,
and its level-outputs together as one value `View`. -/

structure Ports (Msg Level Cmd View : Type) where
  State : Type
  /-- The initial state, and the commands to send before any message. -/
  init : State × List Cmd
  /-- The step function: one message, read with the level-input. -/
  step : State → Msg → Level → State × List Cmd
  /-- Every level-output, from the state and the level-input. -/
  view : State → Level → View

namespace Ports

variable {Msg Level Cmd View : Type}

/-- The spec's four steps, without `Reply` and tags. A tick's input is a
    message or nothing, beside the level-input. Its state is the program's state
    with the commands of `init` not yet sent; they leave on the first tick, ahead
    of that tick's own. -/
def toMachine (P : Ports Msg Level Cmd View) :
    Machine (Option Msg × Level) (List Cmd × View) where
  State := P.State × List Cmd
  init := P.init
  step := fun (msg, level) (state, unsent) =>
    let (state', cmds) := match msg with
      | none => (state, [])
      | some m => P.step state m level
    ((unsent ++ cmds, P.view state' level), (state', []))

/-- A tick with no message, once nothing is unsent, changes no state and sends
    nothing: it only reads the level-outputs. -/
theorem toMachine_step_none (P : Ports Msg Level Cmd View) (state : P.State)
    (level : Level) :
    P.toMachine.step (none, level) (state, [])
      = (([], P.view state level), (state, [])) := rfl

end Ports

end Tea
