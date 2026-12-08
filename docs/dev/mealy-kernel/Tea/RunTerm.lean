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
    before the event and by each output given, else its first state. -/
def keep : List (Option (Output C U V) × List U) × (E × Held U (E := E) (M := M) (S := S)) →
    List (Output C U V) × Held U (E := E) (M := M) (S := S)
  | (results, (e, K)) =>
    let held := (results.getLast?.map (·.2)).getD K.subscriptions
    (results.filterMap (·.1),
     ⟨held, fun u =>
        if u ∈ held then
          (if u ∈ K.subscriptions ∧ ∀ o ∈ results.filterMap (·.1), u ∈ o.subscriptions then
             ((machine u).step e (K.reached u)).2
           else (machine u).init)
        else K.reached u⟩)

/-- The run as a term: feedback through the machines held, around the gate
    stepped down the event's messages. -/
def runTerm (P : Machine M C U V) : Mealy.Machine E (List (Output C U V)) :=
  loopD (Held U (E := E) (M := M) (S := S))
    ⟨P.subscriptions P.init, fun u => (machine u).init⟩
    (((arr stepAll).seq ((each (gate P)).par (arr id))).seq (arr keep))

/-! ### The gate, a message at a time, is the run's turns -/

section Gate
omit [DecidableEq M]

/-- The gate's state when it holds `held` and the program within it is at
    `s`. -/
def gateAt (P : Machine M C U V) (s : P.State) (held : List U) : (gate P).State :=
  (held, (((), (s, ())), ()))

/-- At a message none of whose givers is held, the gate gives nothing beside
    what is held, and keeps its state. -/
theorem gate_step_skip (P : Machine M C U V) (s : P.State) (held : List U) (m : M)
    (givers : List U) (h : givers.all (fun u => !held.contains u) = true) :
    (gate P).step (m, givers) (gateAt P s held) = ((none, held), gateAt P s held) := by
  simp only [gate, gateAt, loopD, Mealy.Machine.seq, par, arr, pick, h, ↓reduceIte,
    Machine.obs]
  rfl

/-- At a message a giver of which is held, the gate gives the program's output
    at it beside what that output holds, and holds that, with the program at
    the state the call left. -/
theorem gate_step_call (P : Machine M C U V) (s : P.State) (held : List U) (m : M)
    (givers : List U) (h : givers.all (fun u => !held.contains u) = false) :
    (gate P).step (m, givers) (gateAt P s held) =
      ((some (P.step s m).2, (P.step s m).2.subscriptions),
       gateAt P (P.step s m).1 (P.step s m).2.subscriptions) := by
  simp only [gate, gateAt, loopD, Mealy.Machine.seq, par, arr, pick, h, Bool.false_eq_true,
    ↓reduceIte, Machine.obs]
  rfl

/-- A message none of whose givers is held is skipped: its turn changes
    nothing. -/
theorem turn_skip (P : Machine M C U V) (s : P.State) (held : List U)
    (outs : List (Output C U V)) (m : M) (givers : List U)
    (h : givers.all (fun u => !held.contains u) = true) :
    turn P (s, held, outs) (m, givers) = (s, held, outs) := by
  simp only [turn, h, ↓reduceIte]

/-- At a message a giver of which is held, its turn calls the program, holds
    what the output holds, and adds the output to those given. -/
theorem turn_call (P : Machine M C U V) (s : P.State) (held : List U)
    (outs : List (Output C U V)) (m : M) (givers : List U)
    (h : givers.all (fun u => !held.contains u) = false) :
    turn P (s, held, outs) (m, givers) =
      ((P.step s m).1, (P.step s m).2.subscriptions, outs ++ [(P.step s m).2]) := by
  simp only [turn, h, Bool.false_eq_true, ↓reduceIte]

/-- Stepped down a list of messages, the gate is left holding what the turns
    over them leave held, with the program at the state they leave it in. -/
theorem gate_stepsFrom_state (P : Machine M C U V) :
    ∀ (os : List (M × List U)) (s : P.State) (held : List U) (acc : List (Output C U V)),
      ((gate P).stepsFrom (gateAt P s held) os).2 =
        gateAt P (os.foldl (turn P) (s, held, acc)).1 (os.foldl (turn P) (s, held, acc)).2.1
  | [], _, _, _ => rfl
  | (m, givers) :: os, s, held, acc => by
    cases h : givers.all (fun u => !held.contains u)
    · simp only [Mealy.Machine.stepsFrom, List.foldl, gate_step_call P s held m givers h,
        turn_call P s held acc m givers h]
      exact gate_stepsFrom_state P os _ _ _
    · simp only [Mealy.Machine.stepsFrom, List.foldl, gate_step_skip P s held m givers h,
        turn_skip P s held acc m givers h]
      exact gate_stepsFrom_state P os _ _ _

/-- What the last of a nonempty list gives is what the last of its tail gives,
    or, if the tail is empty, what its head gives. -/
theorem getLast?_cons_map_getD {α β : Type} (f : α → β) (x : α) (l : List α) (d : β) :
    (((x :: l).getLast?).map f).getD d = ((l.getLast?).map f).getD (f x) := by
  cases l <;> simp [List.getLast?_cons]

/-- Stepped down a list of messages, the gate gives last beside its output what
    the turns over them leave held; at no messages, the gate holds what it held. -/
theorem gate_stepsFrom_held (P : Machine M C U V) :
    ∀ (os : List (M × List U)) (s : P.State) (held : List U) (acc : List (Output C U V)),
      ((((gate P).stepsFrom (gateAt P s held) os).1.getLast?).map (·.2)).getD held =
        (os.foldl (turn P) (s, held, acc)).2.1
  | [], _, _, _ => rfl
  | (m, givers) :: os, s, held, acc => by
    cases h : givers.all (fun u => !held.contains u)
    · simp only [Mealy.Machine.stepsFrom, List.foldl, gate_step_call P s held m givers h,
        turn_call P s held acc m givers h, getLast?_cons_map_getD]
      exact gate_stepsFrom_held P os _ _ _
    · simp only [Mealy.Machine.stepsFrom, List.foldl, gate_step_skip P s held m givers h,
        turn_skip P s held acc m givers h, getLast?_cons_map_getD]
      exact gate_stepsFrom_held P os _ _ _

/-- The outputs the turns over a list of messages add are the outputs the gate
    gives, stepped down it. -/
theorem gate_stepsFrom_outputs (P : Machine M C U V) :
    ∀ (os : List (M × List U)) (s : P.State) (held : List U) (acc : List (Output C U V)),
      (os.foldl (turn P) (s, held, acc)).2.2 =
        acc ++ ((gate P).stepsFrom (gateAt P s held) os).1.filterMap (·.1)
  | [], _, _, acc => (List.append_nil acc).symm
  | (m, givers) :: os, s, held, acc => by
    cases h : givers.all (fun u => !held.contains u)
    · simp only [Mealy.Machine.stepsFrom, List.foldl, gate_step_call P s held m givers h,
        turn_call P s held acc m givers h]
      rw [gate_stepsFrom_outputs P os _ _ _]
      simp
    · simp only [Mealy.Machine.stepsFrom, List.foldl, gate_step_skip P s held m givers h,
        turn_skip P s held acc m givers h, List.filterMap_cons_none]
      exact gate_stepsFrom_outputs P os _ _ _

end Gate

/-- **A run is that term.** -/
theorem Run_eq_runTerm (P : Machine M C U V) :
    (Run P : Mealy.Machine E _) ≈ runTerm P := by
  refine Mealy.Machine.TraceEq.of_map
    (fun st => (st.2, (((), (gateAt P st.1 st.2.subscriptions, ())), ()))) rfl ?_
  rintro ⟨s, K⟩ e
  refine ⟨?_, ?_⟩
  · simp only [Run, runTerm, loopD, Mealy.Machine.seq, par, arr, each, stepAll, keep]
    rw [gate_stepsFrom_outputs P _ s K.subscriptions [], List.nil_append]
  · simp only [Run, runTerm, loopD, Mealy.Machine.seq, par, arr, each, stepAll, keep, id]
    rw [gate_stepsFrom_held P _ s K.subscriptions [], gate_stepsFrom_state P _ s K.subscriptions [],
      gate_stepsFrom_outputs P _ s K.subscriptions [], List.nil_append]

/-- So the congruence of a run is inherited from the kernel's: `each_congr`,
    `loopD_congr`, `par_congr` and `seq_congr`. -/
theorem runTerm_congr {a b : Machine M C U V} (h : a ≈ b) :
    (runTerm a : Mealy.Machine E _) ≈ runTerm b := by
  have h0 : a.subscriptions a.init = b.subscriptions b.init :=
    congrArg Output.subscriptions ((Machine.equiv_iff a b).1 h).1
  unfold runTerm gate
  rw [h0]
  open Mealy.Machine in
  exact loopD_congr (seq_congr (seq_congr (TraceEq.refl _)
    (par_congr (each_congr (loopD_congr (seq_congr (seq_congr (TraceEq.refl _)
      (par_congr h (TraceEq.refl _))) (TraceEq.refl _)))) (TraceEq.refl _)))
    (TraceEq.refl _))

end Tea
