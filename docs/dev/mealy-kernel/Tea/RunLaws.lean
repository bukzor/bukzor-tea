import Tea.Run

/-! ## Laws of a run -/

namespace Tea

namespace Machine
variable {M C U V : Type}

/-- Equivalent programs have equal first outputs. -/
theorem first_eq_of_equiv {a b : Machine M C U V} (h : a ≈ b) : a.first = b.first := by
  have h1 := h [none]
  simp only [Mealy.Machine.run, Mealy.Machine.runFrom, obs, List.cons.injEq] at h1
  exact h1.1

/-- Equivalent programs have a relation of their states that relates their
    first states, under which related states show and hold the same, and at
    each message give the same output and go to related states. -/
theorem exists_rel_of_equiv {a b : Machine M C U V} (h : a ≈ b) :
    ∃ R : a.State → b.State → Prop, R a.init b.init ∧
      ∀ s s', R s s' → a.shown s = b.shown s' ∧
        ∀ m, (a.step s m).2 = (b.step s' m).2 ∧ R (a.step s m).1 (b.step s' m).1 := by
  obtain ⟨R, h0, hS⟩ := (Mealy.Machine.bisim_iff_traceEq _ _).2 h
  refine ⟨R, h0, fun s s' hr => ⟨(hS s s' hr none).1, fun m => ?_⟩⟩
  exact hS s s' hr (some m)

end Machine

variable {M C U V E S : Type} [DecidableEq U] [DecidableEq M] [Subscription U E M S]
open Subscription

omit [DecidableEq M] in
/-- One message's turn, from related states with the same held and outputs,
    goes to related states with the same held and outputs. -/
theorem turn_rel {a b : Machine M C U V} (R : a.State → b.State → Prop)
    (hstep : ∀ s s', R s s' → ∀ m,
      (a.step s m).2 = (b.step s' m).2 ∧ R (a.step s m).1 (b.step s' m).1)
    (s : a.State) (s' : b.State) (held : List U) (outputs : List (Output C U V))
    (offer : M × List U) (hr : R s s') :
    R (turn a (s, held, outputs) offer).1 (turn b (s', held, outputs) offer).1 ∧
      (turn a (s, held, outputs) offer).2 = (turn b (s', held, outputs) offer).2 := by
  obtain ⟨m, givers⟩ := offer
  obtain ⟨hout, hR⟩ := hstep s s' hr m
  simp only [turn]
  split
  · exact ⟨hr, rfl⟩
  · exact ⟨hR, by rw [hout]⟩

omit [DecidableEq M] in
/-- The turns of a list of messages, from related states with the same held
    and outputs, go to related states with the same held and outputs. -/
theorem foldl_turn_rel {a b : Machine M C U V} (R : a.State → b.State → Prop)
    (hstep : ∀ s s', R s s' → ∀ m,
      (a.step s m).2 = (b.step s' m).2 ∧ R (a.step s m).1 (b.step s' m).1)
    (offers : List (M × List U)) :
    ∀ (s : a.State) (s' : b.State) (held : List U) (outputs : List (Output C U V)), R s s' →
      R (offers.foldl (turn a) (s, held, outputs)).1
        (offers.foldl (turn b) (s', held, outputs)).1 ∧
      (offers.foldl (turn a) (s, held, outputs)).2
        = (offers.foldl (turn b) (s', held, outputs)).2 := by
  induction offers with
  | nil => intro s s' held outputs hr; exact ⟨hr, rfl⟩
  | cons offer offers ih =>
    intro s s' held outputs hr
    obtain ⟨h1, h2⟩ := turn_rel R hstep s s' held outputs offer hr
    simp only [List.foldl_cons]
    have e : turn b (s', held, outputs) offer
        = ((turn b (s', held, outputs) offer).1, (turn a (s, held, outputs) offer).2) := by
      rw [h2]
    rw [e]
    exact ih _ _ _ _ h1

/-- Equivalent programs have equivalent runs. -/
theorem Run_congr {a b : Machine M C U V} (h : a ≈ b) :
    (Run a : Mealy.Machine E _) ≈ Run b := by
  obtain ⟨R, h0, hS⟩ := Machine.exists_rel_of_equiv h
  have hsubs : a.subscriptions a.init = b.subscriptions b.init :=
    congrArg Output.subscriptions (Machine.first_eq_of_equiv h)
  refine Mealy.Machine.Bisim.sound ⟨fun st st' => R st.1 st'.1 ∧ st.2 = st'.2,
    ⟨h0, by simp only [Run, hsubs]⟩, ?_⟩
  intro st st' ⟨hr, hK⟩ e
  obtain ⟨s, K⟩ := st
  obtain ⟨s', K'⟩ := st'
  simp only at hr hK
  subst hK
  obtain ⟨h1, h2⟩ := foldl_turn_rel R (fun s s' hr => (hS s s' hr).2) _ s s' K.subscriptions [] hr
  simp only [Run]
  rw [← h2]
  exact ⟨rfl, h1, rfl⟩

omit [DecidableEq U] in
/-- Where each subscription gave no message, nothing is offered. -/
theorem offers_of_silent (gave : List (U × List M)) (h : ∀ g ∈ gave, g.2 = []) :
    offers gave = [] := by
  have hflat : gave.flatMap (·.2) = [] := by
    simp only [List.flatMap_eq_nil_iff]
    exact h
  simp only [offers, hflat, List.eraseDups_nil, List.map_nil]

/-- At an event of no source that a held subscription names, a run gives
    nothing and keeps its state, if each subscription's machine does so at an
    event of none of its own sources (`noop`: the spec's premise on a
    subscription, `python/tea/machine.py`, `Subscription.sources`). -/
theorem Run_step_unheld (P : Machine M C U V)
    (noop : ∀ (u : U) (e : E) q, (∀ s ∈ sources (E := E) (M := M) u, isOf U e s = false) →
      (machine u).step e q = (([] : List M), q))
    (st : (Run P : Mealy.Machine E _).State) (e : E)
    (unheld : ∀ u ∈ st.2.subscriptions, ∀ s ∈ sources (E := E) (M := M) u, isOf U e s = false) :
    (Run P).step e st = ([], st) := by
  obtain ⟨s, K⟩ := st
  have hkeep : ∀ u ∈ K.subscriptions, (machine u).step e (K.reached u) = ([], K.reached u) :=
    fun u hu => noop u e _ (unheld u hu)
  have hnone : offers (K.subscriptions.eraseDups.map fun u =>
      (u, ((machine u).step e (K.reached u)).1)) = [] := by
    apply offers_of_silent
    intro g hg
    obtain ⟨u, hu, rfl⟩ := List.mem_map.1 hg
    rw [hkeep u (List.mem_eraseDups.1 hu)]
  simp only [Run, hnone, List.foldl_nil]
  obtain ⟨subs, reached⟩ := K
  refine Prod.ext rfl (Prod.ext rfl ?_)
  simp only [Held.mk.injEq, true_and]
  funext u
  split
  · rename_i hu
    simp only [hkeep u hu]
  · rfl

end Tea
