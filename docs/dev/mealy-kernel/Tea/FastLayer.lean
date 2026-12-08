import Mealy.Each
import Tea.Subscription

/-! ## The fast layer

`/spec/README.md`, law 7: a host that reads a dense source `D` gives, in place
of every event of `D`, the latest one just before each other event. A
subscription that samples `D`, or names no class its events are of, gives the
same at that stream as at the stream of every event. -/

namespace Tea

variable {E M : Type}

/-- The stream a host that reads `D` gives of a stream, having read `latest`
    last: each event not of `D`, in order, each just after the latest event of
    `D` before it, if there is one. -/
def readFrom (D : E → Bool) : Option E → List E → List E
  | _, [] => []
  | latest, e :: es =>
    if D e then readFrom D (some e) es
    else (match latest with
      | some r => [r, e]
      | none => [e]) ++ readFrom D latest es

/-- The stream a host that reads `D` gives of the stream `xs` of every
    event. So `D1, A, B` is given as `D1, A, D1, B`: the reading is repeated. -/
def fastLayer (D : E → Bool) (xs : List E) : List E := readFrom D none xs

/-- **Law 7, of `Sampled`.** `Sampled(D, at=X)` gives the same samples at the
    stream a host that reads `D` gives as at the stream of every event. -/
theorem sampled_fastLayer (D X : E → Bool) (xs : List E) :
    ((sampled D X).run (fastLayer D xs)).flatten = ((sampled D X).run xs).flatten := by
  sorry

/-- **Law 7, of a subscription that names no class `D`'s events are of.** A
    machine that gives nothing and keeps its state at each event of `D` gives
    the same messages at the stream a host that reads `D` gives as at the
    stream of every event. -/
theorem fastLayer_of_noop (D : E → Bool) (m : Mealy.Machine E (List M))
    (noop : ∀ s x, D x = true → m.step x s = ([], s)) (xs : List E) :
    (m.run (fastLayer D xs)).flatten = (m.run xs).flatten := by
  sorry

end Tea
