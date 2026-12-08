import Mealy.Each
import Tea.Run

/-! ## A run is a kernel term around the program

The run, written with the kernel's `arr`, `seq`, `par` and `loopD` around
`obs P`, and `each`. `/docs/dev/formalization.md`, RUN_TERM. -/

namespace Tea

open Mealy.Machine (arr seq par loopD each)
open Subscription

variable {M C U V E S : Type} [DecidableEq U] [DecidableEq M] [Subscription U E M S]

/-- Before the program: a message is handed on if a subscription that gave it
    is held, else nothing is. Whether it was, and what is held, go beside. -/
def pick : (M × List U) × List U → Option M × (Bool × List U)
  | ((m, givers), held) =>
    if givers.all (fun u => !held.contains u) then (none, (false, held))
    else (some m, (true, held))

/-- After the program: if it was handed a message, its output is given and
    what that holds is now held; else nothing is given and what is held
    stands. -/
def note : Output C U V × (Bool × List U) → (Option (Output C U V) × List U) × List U
  | (o, (true, _)) => ((some o, o.subscriptions), o.subscriptions)
  | (_, (false, held)) => ((none, held), held)

/-- The gate: the program, handed each message only while a subscription that
    gave it is held. It keeps what is held, and gives it beside each output. -/
def gate (P : Machine M C U V) :
    Mealy.Machine (M × List U) (Option (Output C U V) × List U) :=
  loopD (List U) (P.subscriptions P.init)
    (((arr pick).seq (P.obs.par (arr id))).seq (arr note))

/-- Rule 2, before the turns: the messages the held machines give at the
    event, each once, with its givers. The event and the machines go beside. -/
def stepAll : E × Held U (E := E) (M := M) (S := S) →
    List (M × List U) × (E × Held U (E := E) (M := M) (S := S))
  | (e, K) =>
    (offers (K.subscriptions.eraseDups.map fun u =>
        (u, ((machine u).step e (K.reached u)).1)), (e, K))

/-- Rule 5, after the turns: the outputs given, and the machines kept: of each
    subscription held after the last turn, its stepped machine if it was held
    before, else its first state. -/
def keep : List (Option (Output C U V) × List U) × (E × Held U (E := E) (M := M) (S := S)) →
    List (Output C U V) × Held U (E := E) (M := M) (S := S)
  | (results, (e, K)) =>
    let held := (results.getLast?.map (·.2)).getD K.subscriptions
    (results.filterMap (·.1),
     ⟨held, fun u =>
        if u ∈ held then
          (if u ∈ K.subscriptions then ((machine u).step e (K.reached u)).2
           else (machine u).init)
        else K.reached u⟩)

/-- The run as a term: feedback through the machines held, around the gate
    stepped down the event's messages. -/
def runTerm (P : Machine M C U V) : Mealy.Machine E (List (Output C U V)) :=
  loopD (Held U (E := E) (M := M) (S := S))
    ⟨P.subscriptions P.init, fun u => (machine u).init⟩
    (((arr stepAll).seq ((each (gate P)).par (arr id))).seq (arr keep))

/-- **A run is that term.** -/
theorem Run_eq_runTerm (P : Machine M C U V) :
    (Run P : Mealy.Machine E _) ≈ runTerm P := by
  sorry

/-- So the congruence of a run is inherited from the kernel's: `each_congr`,
    `loopD_congr`, `par_congr` and `seq_congr`. -/
theorem runTerm_congr {a b : Machine M C U V} (h : a ≈ b) :
    (runTerm a : Mealy.Machine E _) ≈ runTerm b := by
  sorry

end Tea
