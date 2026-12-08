import Tea.Subscription

/-! ## Thinning

Which events of a dense source a host may leave out of what it gives
`Sampled`. `/spec/README.md`, "What the formalization is owed", 1. -/

namespace Tea

variable {E : Type}

/-- `Thins D X pending xs ys`: `ys` is `xs` with some events of `D` left out,
    and after one is left out an event of `D` is kept before the next event of
    `X` that is not of `D`. `pending` says one has been left out since an event
    of `D` was last kept. -/
inductive Thins (D X : E → Bool) : Bool → List E → List E → Prop
  | nil (pending : Bool) : Thins D X pending [] []
  | keepReading {pending : Bool} {xs ys : List E} (e : E) :
      D e = true → Thins D X false xs ys → Thins D X pending (e :: xs) (e :: ys)
  | keepOther {pending : Bool} {xs ys : List E} (e : E) :
      D e = false → (pending = true → X e = false) → Thins D X pending xs ys →
      Thins D X pending (e :: xs) (e :: ys)
  | leaveOut {pending : Bool} {xs ys : List E} (e : E) :
      D e = true → Thins D X true xs ys → Thins D X pending (e :: xs) ys

/-- **Thinning.** `Sampled(D, at=X)` gives the same samples at a stream as at
    a thinning of it. -/
theorem sampled_thins (D X : E → Bool) {xs ys : List E} (h : Thins D X false xs ys) :
    ((sampled D X).run xs).flatten = ((sampled D X).run ys).flatten := by
  sorry

end Tea
