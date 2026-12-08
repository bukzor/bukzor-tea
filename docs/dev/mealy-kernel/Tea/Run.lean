import Tea.Machine
import Tea.Subscription

/-! ## A run

A program with the machine of each subscription it holds, as one mealy machine
over events: `python/tea/core/run.py`, and `/spec/README.md`, "The pump",
rules 2 and 5. -/

namespace Tea

variable {M C U V E S : Type} [DecidableEq U] [DecidableEq M] [Subscription U E M S]
open Subscription

/-- The subscriptions a run holds, and the state the machine of each has
    reached. The state of one not held is not read. -/
structure Held (U : Type) {E M S : Type} [Subscription U E M S] where
  subscriptions : List U
  reached : (u : U) → (machine u : Mealy.Machine E (List M)).State

/-- The messages given at an event, each once, in the order first given, each
    with the subscriptions that gave it. Rule 2. -/
def offers (gave : List (U × List M)) : List (M × List U) :=
  (gave.flatMap (·.2)).eraseDups.map fun m =>
    (m, (gave.filter fun g => g.2.contains m).map (·.1))

/-- One message's turn, from a state, what is held, and the outputs so far. It
    is skipped if no subscription that gave it is still held. Else the program
    is called, and holds what that output holds. -/
def turn (P : Machine M C U V) :
    P.State × List U × List (Output C U V) → M × List U →
    P.State × List U × List (Output C U V)
  | (s, held, outputs), (m, givers) =>
    if givers.all (fun u => !held.contains u) then (s, held, outputs)
    else ((P.step s m).1, (P.step s m).2.subscriptions, outputs ++ [(P.step s m).2])

/-- A program with the machine of each subscription it holds, as one mealy
    machine over events. At an event it gives the output of each call it
    makes, in order. After it, rule 5: the machine of a subscription then held
    is kept as stepped if the subscription was held before the event and at
    every call of it, and starts at its first state if not; the machine of one
    not then held is not read. `python/tea/core/run.py`, `Run`. -/
def Run (P : Machine M C U V) : Mealy.Machine E (List (Output C U V)) where
  State := P.State × Held U (E := E) (M := M) (S := S)
  init := (P.init, ⟨P.subscriptions P.init, fun u => (machine u).init⟩)
  step e st :=
    let K := st.2
    let after := (offers (K.subscriptions.eraseDups.map fun u =>
        (u, ((machine u).step e (K.reached u)).1))).foldl (turn P)
        (st.1, K.subscriptions, [])
    (after.2.2,
     (after.1,
      ⟨after.2.1, fun u =>
        if u ∈ after.2.1 then
          (if u ∈ K.subscriptions ∧ ∀ o ∈ after.2.2, u ∈ o.subscriptions then
             ((machine u).step e (K.reached u)).2
           else (machine u).init)
        else K.reached u⟩))


end Tea
