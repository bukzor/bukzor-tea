import Mealy.Machine

/-! ## A tea machine

`python/tea/machine.py` and `python/tea/loop.py`: the one shape of a program
and of its parts, what a call of it gives, and the program as one mealy
machine, `obs`. -/

namespace Tea

/-- What one call gives: what it caused, and the subscriptions and the view at
    the state it left. `python/tea/loop.py`, `Output`. -/
structure Output (C U V : Type) where
  caused : List C
  subscriptions : List U
  view : V

/-- A tea machine, of messages `M`, causes `C`, subscriptions `U` and views
    `V`. `python/tea/machine.py`, `Machine`. -/
structure Machine (M C U V : Type) where
  State : Type
  init : State
  update : State → M → State × List C
  view : State → V
  subscriptions : State → List U

namespace Machine
variable {M C U V : Type}

/-- What a state shows and holds, having caused nothing. -/
def shown (P : Machine M C U V) (s : P.State) : Output C U V :=
  ⟨[], P.subscriptions s, P.view s⟩

/-- The output of the first state: what `begin` gives. `python/tea/run.py`. -/
def first (P : Machine M C U V) : Output C U V := P.shown P.init

/-- One call: a message in, the next state and one output out.
    `python/tea/loop.py`, `step`. -/
def step (P : Machine M C U V) (s : P.State) (m : M) : P.State × Output C U V :=
  ((P.update s m).1,
   ⟨(P.update s m).2, P.subscriptions (P.update s m).1, P.view (P.update s m).1⟩)

/-- The outputs of `step` called down a list of messages, from a state. -/
def calls (P : Machine M C U V) : P.State → List M → List (Output C U V)
  | _, [] => []
  | s, m :: ms => (P.step s m).2 :: calls P (P.step s m).1 ms

/-- A tea machine as one mealy machine. At a message it gives what `step`
    gives. At nothing it gives what its state shows and holds, and keeps its
    state. -/
def obs (P : Machine M C U V) : Mealy.Machine (Option M) (Output C U V) :=
  ⟨P.State, P.init, fun x s => match x with
    | none => (P.shown s, s)
    | some m => ((P.step s m).2, (P.step s m).1)⟩

/-- Two tea machines are equivalent when no list of messages, with nothing
    among them, tells them apart. -/
instance : HasEquiv (Machine M C U V) := ⟨fun a b => a.obs ≈ b.obs⟩

/-- Two tea machines are equivalent exactly when their first states show and
    hold the same, and at every list of messages each call gives the same. -/
theorem equiv_iff (a b : Machine M C U V) :
    a ≈ b ↔ a.first = b.first ∧ ∀ ms, a.calls a.init ms = b.calls b.init ms := by
  sorry

end Machine

end Tea
