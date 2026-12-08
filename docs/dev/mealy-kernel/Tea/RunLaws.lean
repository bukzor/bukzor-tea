import Tea.RunTerm

/-! ## Laws of a run -/

namespace Tea

namespace Machine
variable {M C U V : Type}

/-- Equivalent programs have equal first outputs. -/
theorem first_eq_of_equiv {a b : Machine M C U V} (h : a ≈ b) : a.first = b.first := by
  have h1 := h [none]
  simp only [Mealy.Machine.run, Mealy.Machine.runFrom, obs, List.cons.injEq] at h1
  exact h1.1

end Machine

variable {M C U V E S : Type} [DecidableEq U] [DecidableEq M] [Subscription U E M S]
open Subscription

/-- Equivalent programs have equivalent runs. It is inherited: a run is a
    kernel term around the program (`Run_eq_runTerm`), and that term's
    congruence is the kernel's (`runTerm_congr`). -/
theorem Run_congr {a b : Machine M C U V} (h : a ≈ b) :
    (Run a : Mealy.Machine E _) ≈ Run b :=
  ((Run_eq_runTerm a).trans (runTerm_congr h)).trans (Run_eq_runTerm b).symm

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
theorem Run_step_unheld [Sources E S] (P : Machine M C U V)
    (noop : ∀ (u : U) (e : E) q, (∀ s ∈ sources (E := E) (M := M) u, Sources.isOf e s = false) →
      (machine u).step e q = (([] : List M), q))
    (st : (Run P : Mealy.Machine E _).State) (e : E)
    (unheld : ∀ u ∈ st.2.subscriptions, ∀ s ∈ sources (E := E) (M := M) u, Sources.isOf e s = false) :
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
    simp only [hkeep u hu, List.not_mem_nil, false_implies, implies_true, and_true]
    exact ite_eq_left hu
  · rfl

end Tea
