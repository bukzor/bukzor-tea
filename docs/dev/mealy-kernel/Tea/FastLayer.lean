import Mealy.Each
import Tea.Thinning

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

/-- At an event not of `D`, `sampled D X` keeps its state. -/
theorem sampled_step_other_state (D X : E → Bool) {e : E} (hD : D e = false)
    (latest : (sampled D X).State) : ((sampled D X).step e latest).2 = latest := by
  cases hX : X e <;> cases latest <;> simp [sampled, hD, hX]

/-- **Started just after the same event of both streams.** If the host last
    read `latest`, an event of `D` or nothing, then `Sampled(D, at=X)` gives the
    same samples at the rest of the stream it gives, from any state if it has
    read something and from none if not, as at the rest of the stream of every
    event, from `latest`. -/
theorem sampled_readFrom (D X : E → Bool) (latest t : (sampled D X).State)
    (hl : ∀ r, latest = some r → D r = true) (ht : latest = none → t = none)
    (xs : List E) :
    ((sampled D X).runFrom t (readFrom D latest xs)).flatten =
      ((sampled D X).runFrom latest xs).flatten := by
  induction xs generalizing latest t with
  | nil => rfl
  | cons e es ih =>
    cases hD : D e with
    | true =>
      simp only [readFrom, hD, ite_true, Mealy.Machine.runFrom,
        sampled_step_reading D X hD, List.flatten_cons, List.nil_append]
      exact ih (some e) t (fun r h => by cases h; exact hD) (fun h => nomatch h)
    | false =>
      have hs := sampled_step_other_state D X hD latest
      cases latest with
      | none =>
        cases ht rfl
        simp only [readFrom, hD, Bool.false_eq_true, ite_false, List.singleton_append,
          Mealy.Machine.runFrom, List.flatten_cons, hs]
        rw [ih none none (fun _ h => nomatch h) (fun _ => rfl)]
      | some r =>
        simp only [readFrom, hD, Bool.false_eq_true, ite_false, List.cons_append,
          List.nil_append, Mealy.Machine.runFrom, sampled_step_reading D X (hl r rfl),
          List.flatten_cons, List.nil_append, hs]
        rw [ih (some r) (some r) hl (fun h => nomatch h)]

/-- **Law 7, of `Sampled`.** `Sampled(D, at=X)` gives the same samples at the
    stream a host that reads `D` gives as at the stream of every event. -/
theorem sampled_fastLayer (D X : E → Bool) (xs : List E) :
    ((sampled D X).run (fastLayer D xs)).flatten = ((sampled D X).run xs).flatten :=
  sampled_readFrom D X none none (fun _ h => nomatch h) (fun _ => rfl) xs

/-- If the host last read an event of `D` or nothing, the events not of `D` in
    the stream it gives are those of the stream of every event. -/
theorem readFrom_filter (D : E → Bool) (latest : Option E)
    (hl : ∀ r, latest = some r → D r = true) (xs : List E) :
    (readFrom D latest xs).filter (fun e => !D e) = xs.filter (fun e => !D e) := by
  induction xs generalizing latest with
  | nil => rfl
  | cons e es ih =>
    cases hD : D e with
    | true =>
      simp only [readFrom, hD, ite_true, List.filter_cons, Bool.not_true,
        Bool.false_eq_true, ite_false]
      exact ih (some e) fun r h => by cases h; exact hD
    | false =>
      cases latest with
      | none => simp [readFrom, hD, ih none hl]
      | some r => simp [readFrom, hD, hl r rfl, ih (some r) hl]

/-- **Started just after the same event of both streams.** If the host last
    read an event of `D` or nothing, a machine that gives nothing and keeps its
    state at each event of `D` gives the same messages at the rest of the stream
    the host gives as at the rest of the stream of every event, from the same
    state. -/
theorem runFrom_readFrom_of_noop (D : E → Bool) (m : Mealy.Machine E (List M))
    (noop : ∀ s x, D x = true → m.step x s = ([], s)) (latest : Option E)
    (hl : ∀ r, latest = some r → D r = true) (s : m.State) (xs : List E) :
    (m.runFrom s (readFrom D latest xs)).flatten = (m.runFrom s xs).flatten := by
  have noop' : ∀ s x, (!D x) = false → m.step x s = ([], s) :=
    fun s x h => noop s x (by simpa using h)
  rw [Mealy.Machine.runFrom_filter m _ noop' s, Mealy.Machine.runFrom_filter m _ noop' s xs,
    readFrom_filter D latest hl]

/-- **Law 7, of a subscription that names no class `D`'s events are of.** A
    machine that gives nothing and keeps its state at each event of `D` gives
    the same messages at the stream a host that reads `D` gives as at the
    stream of every event. -/
theorem fastLayer_of_noop (D : E → Bool) (m : Mealy.Machine E (List M))
    (noop : ∀ s x, D x = true → m.step x s = ([], s)) (xs : List E) :
    (m.run (fastLayer D xs)).flatten = (m.run xs).flatten :=
  runFrom_readFrom_of_noop D m noop none (fun _ h => nomatch h) m.init xs

/-- **And `Each(D)`'s does not.** On the stream `D1, A, B`, `Each(D)` gives the
    reading once; at the stream the host gives, `D1, A, D1, B`, twice. -/
theorem eachOf_fastLayer_differs :
    ∃ (D : Bool → Bool) (xs : List Bool),
      ((eachOf D).run (fastLayer D xs)).flatten ≠ ((eachOf D).run xs).flatten :=
  ⟨id, [true, false, false], by decide⟩

end Tea
