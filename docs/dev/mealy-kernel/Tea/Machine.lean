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

/-- The state a call leaves shows and holds what the call gave, having caused
    nothing. -/
theorem shown_step (P : Machine M C U V) (s : P.State) (m : M) :
    P.shown (P.step s m).1 =
      ⟨[], (P.step s m).2.subscriptions, (P.step s m).2.view⟩ := rfl

/-- Calls down `m :: ms` give the call at `m`, then the calls down `ms` from the
    state it left. -/
theorem calls_cons (P : Machine M C U V) (s : P.State) (m : M) (ms : List M) :
    P.calls s (m :: ms) = (P.step s m).2 :: P.calls (P.step s m).1 ms := rfl

/-- At nothing, `obs` gives what its state shows and holds. -/
theorem runFrom_obs_none (P : Machine M C U V) (s : P.State) :
    P.obs.runFrom s [none] = [P.shown s] := rfl

/-- At a list of messages, `obs` gives the calls down it. -/
theorem runFrom_obs_some (P : Machine M C U V) (s : P.State) (ms : List M) :
    P.obs.runFrom s (ms.map some) = P.calls s ms := by
  induction ms generalizing s with
  | nil => rfl
  | cons m ms ih => exact congrArg ((P.step s m).2 :: ·) (ih (P.step s m).1)

/-- Two states that show and hold the same, and from which every list of
    messages calls the same, give the same at any input of `obs`, and leave two
    states of which the same is true. -/
theorem obs_step_agree {a b : Machine M C U V} {s : a.State} {t : b.State}
    (hshown : a.shown s = b.shown t) (hcalls : ∀ ms, a.calls s ms = b.calls t ms)
    (x : Option M) :
    (a.obs.step x s).1 = (b.obs.step x t).1 ∧
      (a.shown (a.obs.step x s).2 = b.shown (b.obs.step x t).2 ∧
        ∀ ms, a.calls (a.obs.step x s).2 ms = b.calls (b.obs.step x t).2 ms) := by
  cases x with
  | none => exact ⟨hshown, hshown, hcalls⟩
  | some m =>
    have hm : (a.step s m).2 = (b.step t m).2 := by
      have := hcalls [m]; simp only [calls, List.cons.injEq] at this; exact this.1
    refine ⟨hm, ?_, fun ms => ?_⟩
    · show a.shown (a.step s m).1 = b.shown (b.step t m).1
      rw [shown_step, shown_step, hm]
    · have := hcalls (m :: ms)
      rw [calls_cons, calls_cons, List.cons.injEq] at this
      exact this.2

/-- Two tea machines are equivalent exactly when their first states show and
    hold the same, and at every list of messages each call gives the same. -/
theorem equiv_iff (a b : Machine M C U V) :
    a ≈ b ↔ a.first = b.first ∧ ∀ ms, a.calls a.init ms = b.calls b.init ms := by
  constructor
  · intro h
    refine ⟨?_, fun ms => ?_⟩
    · have h1 : a.obs.runFrom a.init [none] = b.obs.runFrom b.init [none] := h [none]
      rw [runFrom_obs_none, runFrom_obs_none] at h1
      exact (List.cons.inj h1).1
    · have h2 : a.obs.runFrom a.init (ms.map some) = b.obs.runFrom b.init (ms.map some) :=
        h (ms.map some)
      rwa [runFrom_obs_some, runFrom_obs_some] at h2
  · intro ⟨h0, hc⟩
    exact Mealy.Machine.Bisim.sound
      ⟨fun s t => a.shown s = b.shown t ∧ ∀ ms, a.calls s ms = b.calls t ms,
       ⟨h0, hc⟩, fun s t hst x => obs_step_agree hst.1 hst.2 x⟩

end Machine

end Tea
