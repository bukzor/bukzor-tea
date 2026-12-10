import Mealy.Each
import Tea.Thinning

/-! ## The stream a host gives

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
def hostStream (D : E → Bool) (xs : List E) : List E := readFrom D none xs

/-- Whether each event not of `D` comes just after one of `D`, `after` saying
    whether the stream so far ended in one. -/
def denseAfter (D : E → Bool) : Bool → List E → Bool
  | _, [] => true
  | after, e :: es => (D e || after) && denseAfter D (D e) es

/-- A stream of a dense source `D`: an event of `D` comes before the first
    other event and between each two. -/
def Dense (D : E → Bool) (xs : List E) : Prop := denseAfter D false xs = true

instance (D : E → Bool) (xs : List E) : Decidable (Dense D xs) :=
  inferInstanceAs (Decidable (_ = true))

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
theorem sampled_hostStream (D X : E → Bool) (xs : List E) :
    ((sampled D X).run (hostStream D xs)).flatten = ((sampled D X).run xs).flatten :=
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
theorem hostStream_of_noop (D : E → Bool) (m : Mealy.Machine E (List M))
    (noop : ∀ s x, D x = true → m.step x s = ([], s)) (xs : List E) :
    (m.run (hostStream D xs)).flatten = (m.run xs).flatten :=
  runFrom_readFrom_of_noop D m noop none (fun _ h => nomatch h) m.init xs

/-- **And `Each(D)`'s does not.** Of the stream `D1, D2, A`, a dense source's,
    `Each(D)` gives both readings; at the stream the host gives, `D2, A`, one. -/
theorem eachOf_hostStream_differs :
    ∃ (D : Nat → Bool) (xs : List Nat), Dense D xs ∧
      ((eachOf D).run (hostStream D xs)).flatten ≠ ((eachOf D).run xs).flatten :=
  ⟨(· != 0), [1, 2, 0], by decide, by decide⟩

/-! ### Started anywhere, of a dense source's stream

The spec's premise, since `394500c`: as `D` is dense, an event of it comes
before the first other event and between each two. -/

/-- The latest event of `D` in a stream, having read `latest` before it. -/
def lastRead (D : E → Bool) : Option E → List E → Option E
  | latest, [] => latest
  | latest, e :: es => lastRead D (if D e then some e else latest) es

/-- The stream a host gives of two streams joined is what it gives of the
    first, then what it gives of the second having read the first. -/
theorem readFrom_append (D : E → Bool) (latest : Option E) (pre rest : List E) :
    readFrom D latest (pre ++ rest) =
      readFrom D latest pre ++ readFrom D (lastRead D latest pre) rest := by
  induction pre generalizing latest with
  | nil => rfl
  | cons e pre ih =>
    cases hD : D e <;> simp [readFrom, lastRead, hD, ih]

/-- What follows a stream in which each event not of `D` comes just after one
    of `D` is, from some point, such a stream. -/
theorem denseAfter_append {D : E → Bool} {after : Bool} {pre rest : List E}
    (h : denseAfter D after (pre ++ rest) = true) :
    ∃ after', denseAfter D after' rest = true := by
  induction pre generalizing after with
  | nil => exact ⟨after, h⟩
  | cons e pre ih =>
    simp only [List.cons_append, denseAfter, Bool.and_eq_true] at h
    exact ih h.2

/-- The rest of a dense source's stream, after an event not of `D`, is a
    dense source's stream. -/
theorem Dense.rest {D : E → Bool} {pre rest : List E} {e : E}
    (h : Dense D (pre ++ e :: rest)) (he : D e = false) : Dense D rest := by
  obtain ⟨after, h⟩ := denseAfter_append h
  simp only [denseAfter, he, Bool.and_eq_true] at h
  exact h.2

/-- Of a dense source's stream a host gives the same whatever it read before:
    it repeats no reading. -/
theorem readFrom_of_dense (D : E → Bool) (latest : Option E) {xs : List E}
    (h : Dense D xs) : readFrom D latest xs = hostStream D xs := by
  cases xs with
  | nil => rfl
  | cons e es =>
    have hD : D e = true := by
      simp only [Dense, denseAfter, Bool.or_false, Bool.and_eq_true] at h
      exact h.1
    simp [hostStream, readFrom, hD]

/-- **Law 7, started anywhere.** Of a dense source's stream, the stream the
    host gives after an event not of `D` is the stream it gives of the rest.
    So a machine started at its first state just after the same event of both
    streams is a machine at the heads of two streams of which the law holds
    (`sampled_hostStream`, `hostStream_of_noop`). -/
theorem hostStream_rest (D : E → Bool) {pre rest : List E} {e : E}
    (h : Dense D (pre ++ e :: rest)) (he : D e = false) :
    hostStream D (pre ++ e :: rest) = hostStream D (pre ++ [e]) ++ hostStream D rest := by
  have hsplit : pre ++ e :: rest = (pre ++ [e]) ++ rest := by simp
  rw [hostStream, hsplit, readFrom_append, readFrom_of_dense D _ (h.rest he)]
  rfl

/-- **Law 7, started just after a reading the host kept.** Of a dense
    source's stream, the stream the host gives after a reading it kept, the
    one just before an event not of `D`, is the stream it gives of the rest of
    the stream of every event after that reading. So a machine started there
    is again at the heads of two streams of which the law holds. -/
theorem hostStream_rest_reading (D : E → Bool) {pre rest : List E} {r e : E}
    (h : Dense D (pre ++ r :: e :: rest)) (hr : D r = true) (he : D e = false) :
    hostStream D (pre ++ r :: e :: rest) = hostStream D pre ++ r :: hostStream D (e :: rest) := by
  have hrest : Dense D rest := by
    have h' : Dense D ((pre ++ [r]) ++ e :: rest) := by simpa using h
    exact h'.rest he
  have hlast : ∀ latest, lastRead D latest [r] = some r := by
    intro latest; simp [lastRead, hr]
  have hsplit : pre ++ r :: e :: rest = pre ++ ([r] ++ e :: rest) := by simp
  have h1 : readFrom D (some r) rest = readFrom D none rest := readFrom_of_dense D _ hrest
  simp only [hostStream]
  rw [hsplit, readFrom_append, readFrom_append, hlast]
  simp only [readFrom, hr, he, h1, if_true, Bool.false_eq_true, if_false, List.nil_append,
    List.cons_append]

end Tea
