import Mealy.Semantics

/-! # Equivalence

Trace equivalence is the definition, because random testing can check it.
Bisimulation is the proof technique. `decEquiv` decides it. -/

namespace Mealy.Machine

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

/-! ## Congruence: equivalent parts may be swapped inside any context -/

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

/-! ## Deciding equivalence -/

/-- Every input list of length at most `k`. -/
def inputsUpTo (a : Ty) : Nat → List (List a.denote)
  | 0     => [[]]
  | k + 1 => [] :: a.elems.flatMap fun x => (inputsUpTo a k).map (x :: ·)

/-- Bounded check: do two machines agree on every input of length at most `k`? -/
def agreeUpTo {a b : Ty} (m n : Machine a b) (k : Nat) : Bool :=
  (inputsUpTo a k).all fun xs => m.run xs == n.run xs

/-- Explore the pairs of states reachable from the two initial states, one
    round per call, comparing outputs on every input. `fuel` bounds the rounds;
    each round either finds a new pair or stops. -/
def decEquivLoop {a b : Ty} (m n : Machine a b) :
    Nat → (frontier seen : List (m.stateTy.denote × n.stateTy.denote)) → Bool
  | 0, _, _ => true
  | fuel + 1, frontier, seen =>
      let steps := frontier.flatMap fun p =>
        a.elems.map fun x => (m.step x p.1, n.step x p.2)
      if steps.all fun r => r.1.1 == r.2.1 then
        let next := ((steps.map fun r => (r.1.2, r.2.2)).eraseDups).filter (· ∉ seen)
        if next.isEmpty then true else decEquivLoop m n fuel next (next ++ seen)
      else false

/-- Decision procedure for `≈`. Exact, not bounded: there are finitely many
    pairs of states. -/
def decEquiv {a b : Ty} (m n : Machine a b) : Bool :=
  decEquivLoop m n (m.stateTy.card * n.stateTy.card) [(m.init, n.init)] [(m.init, n.init)]

theorem decEquiv_correct {a b : Ty} (m n : Machine a b) : decEquiv m n = true ↔ m ≈ n := sorry

end Mealy.Machine
