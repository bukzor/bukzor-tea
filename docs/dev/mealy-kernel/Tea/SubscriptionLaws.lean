import Tea.Subscription

/-! ## A subscription does nothing at an event of none of its sources

The spec's premise on a subscription (`python/tea/machine.py`,
`Subscription.sources`), of the two the library has. `/docs/dev/formalization.md`,
NOOP. -/

namespace Tea

variable {E : Type}

/-- At an event not of its class, `Each(C)` gives nothing and keeps its state. -/
theorem eachOf_noop (C : E → Bool) (e : E) (q : (eachOf C).State) (h : C e = false) :
    (eachOf C).step e q = ([], q) := by
  sorry

/-- At an event of neither of its classes, `Sampled(D, at=X)` gives nothing and
    keeps its state. -/
theorem sampled_noop (D X : E → Bool) (e : E) (q : (sampled D X).State)
    (hD : D e = false) (hX : X e = false) :
    (sampled D X).step e q = ([], q) := by
  sorry

end Tea
