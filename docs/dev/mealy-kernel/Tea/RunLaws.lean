import Tea.Run

/-! ## Laws of a run -/

namespace Tea

variable {M C U V E S : Type} [DecidableEq U] [DecidableEq M] [Subscription U E M S]
open Subscription

/-- Equivalent programs have equivalent runs. -/
theorem Run_congr {a b : Machine M C U V} (h : a ≈ b) :
    (Run a : Mealy.Machine E _) ≈ Run b := by
  sorry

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
  sorry

end Tea
