import Mealy.Semantics

namespace Mealy

namespace Machine

/-! ## 5. Equivalence

Trace equivalence is the testable definition; bisimulation is the proof technique. -/

def TraceEq {a b : Ty} (m n : Machine a b) : Prop := ∀ xs, m.run xs = n.run xs

instance {a b : Ty} : HasEquiv (Machine a b) := ⟨TraceEq⟩

theorem TraceEq.refl {a b : Ty} (m : Machine a b) : m ≈ m := fun _ => rfl
theorem TraceEq.symm {a b : Ty} {m n : Machine a b} (h : m ≈ n) : n ≈ m :=
  fun xs => (h xs).symm
theorem TraceEq.trans {a b : Ty} {m n p : Machine a b} (h₁ : m ≈ n) (h₂ : n ≈ p) : m ≈ p :=
  fun xs => (h₁ xs).trans (h₂ xs)

theorem TraceEq.equivalence {a b : Ty} : Equivalence (@TraceEq a b) :=
  ⟨TraceEq.refl, TraceEq.symm, TraceEq.trans⟩

def Bisim {a b : Ty} (m n : Machine a b) : Prop :=
  ∃ R : m.stateTy.denote → n.stateTy.denote → Prop,
    R m.init n.init ∧
    ∀ sm sn, R sm sn → ∀ x,
      (m.step x sm).1 = (n.step x sn).1 ∧ R (m.step x sm).2 (n.step x sn).2

theorem runFrom_eq_of_bisim {a b : Ty} {m n : Machine a b}
    (R : m.stateTy.denote → n.stateTy.denote → Prop)
    (hR : ∀ sm sn, R sm sn → ∀ x,
      (m.step x sm).1 = (n.step x sn).1 ∧ R (m.step x sm).2 (n.step x sn).2) :
    ∀ xs sm sn, R sm sn → m.runFrom sm xs = n.runFrom sn xs
  | [], _, _, _ => rfl
  | x :: xs, sm, sn, h => by
      have hx := hR sm sn h x
      simp [runFrom, hx.1, runFrom_eq_of_bisim R hR xs _ _ hx.2]

theorem Bisim.sound {a b : Ty} {m n : Machine a b} : Bisim m n → m ≈ n :=
  fun ⟨R, h0, hR⟩ xs => runFrom_eq_of_bisim R hR xs _ _ h0

/-- Prove `≈` by giving the state of `n` as a function of the state of `m`. -/
theorem TraceEq.of_map {a b : Ty} {m n : Machine a b}
    (φ : m.stateTy.denote → n.stateTy.denote) (h0 : n.init = φ m.init)
    (hs : ∀ s x, (m.step x s).1 = (n.step x (φ s)).1 ∧
                 (n.step x (φ s)).2 = φ (m.step x s).2) : m ≈ n :=
  Bisim.sound ⟨fun s t => t = φ s, h0, fun s _ ht x => ht ▸ hs s x⟩

theorem bisim_iff_traceEq {a b : Ty} (m n : Machine a b) : Bisim m n ↔ m ≈ n :=
  ⟨Bisim.sound, fun h =>
    ⟨fun sm sn => ∀ xs, m.runFrom sm xs = n.runFrom sn xs, h, fun sm sn hR x =>
      ⟨by have := hR [x]; simpa [runFrom] using this,
       fun xs => by have := hR (x :: xs); simp [runFrom] at this; exact this.2⟩⟩⟩

/-- Congruence: equivalent parts may be swapped inside any context.
    Needed before any rewrite can be applied under a combinator. -/
theorem seq_congr {a b c : Ty} {m m' : Machine a b} {n n' : Machine b c}
    (hm : m ≈ m') (hn : n ≈ n') : m ⟫ n ≈ m' ⟫ n' := by
  obtain ⟨Rm, hm0, hmS⟩ := (bisim_iff_traceEq _ _).2 hm
  obtain ⟨Rn, hn0, hnS⟩ := (bisim_iff_traceEq _ _).2 hn
  refine Bisim.sound ⟨fun s t => Rm s.1 t.1 ∧ Rn s.2 t.2, ⟨hm0, hn0⟩, ?_⟩
  intro s t h x
  have h1 := hmS _ _ h.1 x
  have h2 := hnS _ _ h.2 (m.step x s.1).1
  simp only [step]
  rw [← h1.1]
  exact ⟨h2.1, h1.2, h2.2⟩

theorem par_congr {a b c d : Ty} {m m' : Machine a b} {n n' : Machine c d}
    (hm : m ≈ m') (hn : n ≈ n') : m ∥ n ≈ m' ∥ n' := by
  obtain ⟨Rm, hm0, hmS⟩ := (bisim_iff_traceEq _ _).2 hm
  obtain ⟨Rn, hn0, hnS⟩ := (bisim_iff_traceEq _ _).2 hn
  refine Bisim.sound ⟨fun s t => Rm s.1 t.1 ∧ Rn s.2 t.2, ⟨hm0, hn0⟩, ?_⟩
  intro s t h x
  have h1 := hmS _ _ h.1 x.1
  have h2 := hnS _ _ h.2 x.2
  simp only [step]
  rw [h1.1, h2.1]
  exact ⟨rfl, h1.2, h2.2⟩

theorem loopD_congr {a b s : Ty} {i : s.denote} {f f' : Machine (.prod a s) (.prod b s)}
    (h : f ≈ f') : Machine.loopD s i f ≈ Machine.loopD s i f' := by
  obtain ⟨R, h0, hS⟩ := (bisim_iff_traceEq _ _).2 h
  refine Bisim.sound ⟨fun s t => s.1 = t.1 ∧ R s.2 t.2, ⟨rfl, h0⟩, ?_⟩
  intro s t hst x
  have h1 := hS _ _ hst.2 (x, s.1)
  simp only [step]
  rw [← hst.1, h1.1]
  exact ⟨rfl, rfl, h1.2⟩

/-- Explore the pairs of states reachable from the two initial states, one
    round per call, comparing outputs on every input. `fuel` bounds the rounds;
    each round either finds a new pair or stops. -/
def decEqLoop {a b : Ty} (m n : Machine a b) :
    Nat → (frontier seen : List (m.stateTy.denote × n.stateTy.denote)) → Bool
  | 0, _, _ => true
  | fuel + 1, frontier, seen =>
      let steps := frontier.flatMap fun p =>
        a.elems.map fun x => (m.step x p.1, n.step x p.2)
      if steps.all fun r => r.1.1 == r.2.1 then
        let next := ((steps.map fun r => (r.1.2, r.2.2)).eraseDups).filter (· ∉ seen)
        if next.isEmpty then true else decEqLoop m n fuel next (next ++ seen)
      else false

/-- Decision procedure for `≈`. Exact, not bounded: there are finitely many
    pairs of states. -/
def decEq {a b : Ty} (m n : Machine a b) : Bool :=
  decEqLoop m n (m.stateTy.card * n.stateTy.card) [(m.init, n.init)] [(m.init, n.init)]

/-- If a bisimulation relates every frontier pair, the loop finds no
    disagreement, whatever its fuel. -/
theorem decEqLoop_of_bisim {a b : Ty} {m n : Machine a b}
    (R : m.stateTy.denote → n.stateTy.denote → Prop)
    (hR : ∀ sm sn, R sm sn → ∀ x,
      (m.step x sm).1 = (n.step x sn).1 ∧ R (m.step x sm).2 (n.step x sn).2) :
    ∀ fuel frontier seen, (∀ p ∈ frontier, R p.1 p.2) →
      decEqLoop m n fuel frontier seen = true
  | 0, _, _, _ => by simp [decEqLoop]
  | fuel + 1, frontier, seen, hf => by
      have hall : ∀ p ∈ frontier, ∀ x ∈ a.elems,
          (m.step x p.1).1 = (n.step x p.2).1 ∧ R (m.step x p.1).2 (n.step x p.2).2 :=
        fun p hp x _ => hR p.1 p.2 (hf p hp) x
      simp only [decEqLoop]
      split
      · split
        · rfl
        · apply decEqLoop_of_bisim R hR
          intro q hq
          simp only [List.mem_filter, List.mem_eraseDups, List.mem_map, List.mem_flatMap] at hq
          obtain ⟨⟨r, ⟨p, hp, x, hx, rfl⟩, rfl⟩, -⟩ := hq
          exact (hall p hp x hx).2
      · next hne => exact absurd (by simpa using fun p hp x hx => (hall p hp x hx).1) hne

/-- Completeness: `decEq` accepts every pair of equivalent machines. -/
theorem decEq_complete {a b : Ty} {m n : Machine a b} (h : m ≈ n) : decEq m n = true := by
  obtain ⟨R, h0, hR⟩ := (bisim_iff_traceEq m n).2 h
  exact decEqLoop_of_bisim R hR _ _ _ (by simpa using h0)

/-- `elems` lists exactly `card` values. -/
theorem _root_.Mealy.Ty.elems_length : (t : Ty) → t.elems.length = t.card
  | .unit => rfl
  | .sum a b => by simp [Ty.elems, Ty.card, Ty.elems_length a, Ty.elems_length b]
  | .prod a b => by
      simp [Ty.elems, Ty.card, List.length_flatMap, List.map_const',
        Ty.elems_length a, Ty.elems_length b]

/-- Widening a filter so that it also accepts one more element of the list
    strictly raises the count. -/
private theorem countP_lt_of_mono {α : Type} {p q : α → Bool} :
    ∀ {l : List α}, (∀ x ∈ l, p x → q x) → ∀ y ∈ l, q y → ¬ p y →
      l.countP p < l.countP q
  | [], _, _, hy, _, _ => absurd hy (List.not_mem_nil)
  | z :: l, hpq, y, hy, hqy, hpy => by
      have hmono : l.countP p ≤ l.countP q :=
        List.countP_mono_left fun x hx => hpq x (List.mem_cons_of_mem z hx)
      rcases List.mem_cons.1 hy with rfl | hy
      · simp [hqy, hpy]; omega
      · have ih := countP_lt_of_mono (fun x hx => hpq x (List.mem_cons_of_mem z hx)) y hy hqy hpy
        have hz := hpq z (List.mem_cons_self ..)
        simp only [List.countP_cons]
        split <;> split <;> simp_all <;> omega

/-- From the pair of states `p`, every input gives equal outputs and leads to a
    pair in `S`. A list on which this holds everywhere is a bisimulation. -/
def AgreeStep {a b : Ty} (m n : Machine a b) (S : List (m.stateTy.denote × n.stateTy.denote))
    (p : m.stateTy.denote × n.stateTy.denote) : Prop :=
  ∀ x, (m.step x p.1).1 = (n.step x p.2).1 ∧ ((m.step x p.1).2, (n.step x p.2).2) ∈ S

/-- If the loop accepts, the pairs it has seen extend to a list `S` with
    `AgreeStep` at every member. Invariant: every seen pair is on the frontier
    or already satisfies `AgreeStep` within `seen`. The fuel hypothesis says
    the fuel outlasts the rounds: each round adds a pair not seen before, and
    there are only `elems.length` pairs. -/
theorem decEqLoop_sound {a b : Ty} {m n : Machine a b} :
    ∀ fuel frontier seen, decEqLoop m n fuel frontier seen = true →
      (∀ p ∈ seen, p ∈ frontier ∨ AgreeStep m n seen p) →
      (Ty.prod m.stateTy n.stateTy).elems.length <
        (Ty.prod m.stateTy n.stateTy).elems.countP (fun q => decide (q ∈ seen)) + fuel →
      ∃ S, (∀ p ∈ seen, p ∈ S) ∧ ∀ p ∈ S, AgreeStep m n S p
  | 0, _, seen, _, _, hfuel => by
      have := List.countP_le_length (p := fun q => decide (q ∈ seen))
        (l := (Ty.prod m.stateTy n.stateTy).elems)
      omega
  | fuel + 1, frontier, seen, h, hinv, hfuel => by
      simp only [decEqLoop] at h
      generalize hnext : (((frontier.flatMap fun p => a.elems.map fun x =>
          (m.step x p.1, n.step x p.2)).map fun r => (r.1.2, r.2.2)).eraseDups.filter
          (· ∉ seen)) = next at h
      have hnew : ∀ q ∈ next, q ∉ seen := by
        subst hnext; intro q hq; simpa using (List.mem_filter.1 hq).2
      split at h
      · next hall =>
        simp only [List.all_eq_true, List.mem_flatMap, List.mem_map, beq_iff_eq] at hall
        -- Every frontier pair agrees on every input, and its successors are
        -- in `seen` or in `next`.
        have hfront : ∀ p ∈ frontier, ∀ x,
            (m.step x p.1).1 = (n.step x p.2).1 ∧
            (((m.step x p.1).2, (n.step x p.2).2) ∈ seen ∨
             ((m.step x p.1).2, (n.step x p.2).2) ∈ next) := by
          intro p hp x
          have hx := Ty.elems_complete a x
          refine ⟨hall _ ⟨p, hp, x, hx, rfl⟩, ?_⟩
          by_cases hs : ((m.step x p.1).2, (n.step x p.2).2) ∈ seen
          · exact .inl hs
          · refine .inr ?_
            subst hnext
            simp only [List.mem_filter, List.mem_eraseDups, List.mem_map, List.mem_flatMap]
            exact ⟨⟨_, ⟨p, hp, x, hx, rfl⟩, rfl⟩, by simpa using hs⟩
        split at h
        · next hemp =>
          refine ⟨seen, fun _ hp => hp, fun p hp => ?_⟩
          rcases hinv p hp with hf | hc
          · intro x
            obtain ⟨ho, hs | hn⟩ := hfront p hf x
            · exact ⟨ho, hs⟩
            · rw [List.isEmpty_iff.1 hemp] at hn
              exact absurd hn List.not_mem_nil
          · exact hc
        · next hne =>
          obtain ⟨q, hq⟩ := List.exists_mem_of_ne_nil _ (fun e => hne (List.isEmpty_iff.2 e))
          obtain ⟨S, hS, hcl⟩ := decEqLoop_sound fuel _ _ h
            (fun p hp => by
              rcases List.mem_append.1 hp with hn | hs
              · exact .inl hn
              · refine .inr ?_
                rcases hinv p hs with hf | hc
                · intro x
                  obtain ⟨ho, hs' | hn'⟩ := hfront p hf x
                  · exact ⟨ho, List.mem_append_right _ hs'⟩
                  · exact ⟨ho, List.mem_append_left _ hn'⟩
                · intro x
                  exact ⟨(hc x).1, List.mem_append_right _ (hc x).2⟩)
            (by
              have hlt := countP_lt_of_mono
                (l := (Ty.prod m.stateTy n.stateTy).elems)
                (p := fun r => decide (r ∈ seen))
                (q := fun r => decide (r ∈ next ++ seen))
                (fun x _ hx => by simp at hx ⊢; exact .inr hx)
                q (Ty.elems_complete (.prod m.stateTy n.stateTy) q)
                (by simp [hq]) (by simpa using hnew q hq)
              omega)
          exact ⟨S, fun p hp => hS p (List.mem_append_right _ hp), hcl⟩
      · simp at h

/-- Soundness: `decEq` accepts only equivalent machines. -/
theorem decEq_sound {a b : Ty} {m n : Machine a b} (h : decEq m n = true) : m ≈ n := by
  have hinit := Ty.elems_complete (.prod m.stateTy n.stateTy) (m.init, n.init)
  obtain ⟨S, hS, hcl⟩ := decEqLoop_sound _ _ _ h (fun p hp => .inl hp) (by
    have hpos : 0 < (Ty.prod m.stateTy n.stateTy).elems.countP
        (fun q => decide (q ∈ [(m.init, n.init)])) :=
      List.countP_pos_iff.2 ⟨_, hinit, by simp⟩
    have hlen := Ty.elems_length (.prod m.stateTy n.stateTy)
    simp only [Ty.card] at hlen
    omega)
  exact Bisim.sound ⟨fun sm sn => (sm, sn) ∈ S, hS _ (List.mem_singleton_self _),
    fun sm sn hs x => hcl (sm, sn) hs x⟩

theorem decEq_correct {a b : Ty} (m n : Machine a b) : decEq m n = true ↔ m ≈ n :=
  ⟨decEq_sound, decEq_complete⟩

end Machine

end Mealy
