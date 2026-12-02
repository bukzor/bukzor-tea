/-
MealyKernel.lean  --  SKELETON. Runs with `lean MealyKernel.lean`; nothing is
proved. See CLAUDE.md.

Goal: a concrete floor for the plan.
  * four combinators over a closed universe of finite types
  * one semantics (compile every term to a Mealy step function)
  * laws stated as trace equivalence, so they are testable before proved
  * a normal form (single Mealy machine) and a verified-pass interface

Legend:  `sorry` = proof or definition still owed.   TODO = design work still owed.
Sections are ordered so that each depends only on the ones above it.
-/
namespace MealyKernel

/-! ## 1. Closed universe of finite types

`unit`, `sum`, and `prod` commit to no target. A bit is `sum unit unit`, and
how a `sum` is laid out in memory or in wires is a backend's choice. -/

inductive Ty where
  | unit
  | sum  (a b : Ty)
  | prod (a b : Ty)
  deriving DecidableEq, Repr

@[reducible] def Ty.denote : Ty → Type
  | .unit     => Unit
  | .sum a b  => a.denote ⊕ b.denote
  | .prod a b => a.denote × b.denote

/-- Every value of a type code, in a fixed order. Finiteness, made executable. -/
def Ty.elems : (t : Ty) → List t.denote
  | .unit     => [()]
  | .sum a b  => (Ty.elems a).map .inl ++ (Ty.elems b).map .inr
  | .prod a b => (Ty.elems a).flatMap fun x => (Ty.elems b).map fun y => (x, y)

/-- Number of values. The target-neutral size of a type. -/
def Ty.card : Ty → Nat
  | .unit     => 1
  | .sum a b  => a.card + b.card
  | .prod a b => a.card * b.card

abbrev Ty.bit : Ty := .sum .unit .unit
def Ty.ofBool (v : Bool) : Ty.bit.denote := if v then .inr () else .inl ()
def Ty.toBool : Ty.bit.denote → Bool
  | .inl _ => false
  | .inr _ => true

instance Ty.instDecEq : (t : Ty) → DecidableEq t.denote
  | .unit     => inferInstanceAs (DecidableEq Unit)
  | .sum a b  => let _ := instDecEq a; let _ := instDecEq b
                 inferInstanceAs (DecidableEq (a.denote ⊕ b.denote))
  | .prod a b => let _ := instDecEq a; let _ := instDecEq b
                 inferInstanceAs (DecidableEq (a.denote × b.denote))

/-- A printable form of a value. Bits print as `0` and `1`. -/
def Ty.render : (t : Ty) → t.denote → String
  | .unit,          _ => "()"
  | .sum .unit .unit, v => if Ty.toBool v then "1" else "0"
  | .sum a _,  .inl x => s!"L{render a x}"
  | .sum _ b,  .inr y => s!"R{render b y}"
  | .prod a b,      v => s!"({render a v.1},{render b v.2})"

/-- The first value in `elems` order. -/
def Ty.default : (t : Ty) → t.denote
  | .unit     => ()
  | .sum a _  => .inl a.default
  | .prod a b => (a.default, b.default)
instance (t : Ty) : Inhabited t.denote := ⟨t.default⟩

theorem Ty.elems_complete : (t : Ty) → (x : t.denote) → x ∈ t.elems
  | .unit, () => by simp [elems]
  | .sum a _, .inl x => by simp [elems, elems_complete a x]
  | .sum _ b, .inr y => by simp [elems, elems_complete b y]
  | .prod a b, (x, y) => by simp [elems, elems_complete a x, elems_complete b y]

-- TODO: add `vec (n : Nat) (a : Ty)` once the basics work; it is sugar for nested `prod`.


/-! ## 2. Pure (memoryless) functions, as data

Products, sums, and distribution of one over the other. Being data (not
closures) is what lets an optimizer inspect, compare, and rewrite the memoryless
part. The basis is complete (`ofFun`) with no primitive operations. -/

inductive Fn : Ty → Ty → Type where
  | id    {a : Ty}                               : Fn a a
  | comp  {a b c : Ty} (f : Fn a b) (g : Fn b c) : Fn a c
  | fst   {a b : Ty}                             : Fn (.prod a b) a
  | snd   {a b : Ty}                             : Fn (.prod a b) b
  | pair  {a b c : Ty} (f : Fn a b) (g : Fn a c) : Fn a (.prod b c)
  | drop  {a : Ty}                               : Fn a .unit
  | inl   {a b : Ty}                             : Fn a (.sum a b)
  | inr   {a b : Ty}                             : Fn b (.sum a b)
  | case  {a b c : Ty} (f : Fn a c) (g : Fn b c) : Fn (.sum a b) c
  | distr {a b c : Ty} : Fn (.prod (.sum a b) c) (.sum (.prod a c) (.prod b c))

def Fn.eval {a b : Ty} : Fn a b → a.denote → b.denote
  | .id,       x => x
  | .comp f g, x => g.eval (f.eval x)
  | .fst,      x => x.1
  | .snd,      x => x.2
  | .pair f g, x => (f.eval x, g.eval x)
  | .drop,     _ => ()
  | .inl,      x => .inl x
  | .inr,      x => .inr x
  | .case f g, x => match x with
      | .inl y => f.eval y
      | .inr z => g.eval z
  | .distr,    x => match x.1 with
      | .inl y => .inl (y, x.2)
      | .inr z => .inr (z, x.2)

/-- Number of constructors. The target-neutral size of a function term. -/
def Fn.size {a b : Ty} : Fn a b → Nat
  | .comp f g | .pair f g | .case f g => f.size + g.size + 1
  | _ => 1

namespace Fn
def swap   {a b : Ty} : Fn (.prod a b) (.prod b a) := .pair .snd .fst
def prodMap {a b c d : Ty} (f : Fn a b) (g : Fn c d) : Fn (.prod a c) (.prod b d) :=
  .pair (.comp .fst f) (.comp .snd g)
def assocL {a b c : Ty} : Fn (.prod a (.prod b c)) (.prod (.prod a b) c) :=
  .pair (.pair .fst (.comp .snd .fst)) (.comp .snd .snd)
def assocR {a b c : Ty} : Fn (.prod (.prod a b) c) (.prod a (.prod b c)) :=
  .pair (.comp .fst .fst) (.pair (.comp .fst .snd) .snd)

/-- Extensional equality of pure functions is decidable: enumerate the inputs. -/
def beq {a b : Ty} (f g : Fn a b) : Bool := a.elems.all fun x => f.eval x == g.eval x

/-- The constant function. -/
def const {a : Ty} : (b : Ty) → b.denote → Fn a b
  | .unit,     _      => .drop
  | .sum b _,  .inl v => .comp (const b v) .inl
  | .sum _ c,  .inr v => .comp (const c v) .inr
  | .prod b c, v      => .pair (const b v.1) (const c v.2)

/-- Case analysis on every value of `a`, with `c` carried alongside. -/
def tab : (a : Ty) → {c b : Ty} → (a.denote → Fn c b) → Fn (.prod a c) b
  | .unit,       _, _, k => .comp .snd (k ())
  | .sum a₁ a₂,  _, _, k =>
      .comp .distr (.case (tab a₁ fun x => k (.inl x)) (tab a₂ fun x => k (.inr x)))
  | .prod a₁ a₂, _, _, k =>
      .comp assocR (tab a₁ fun x => tab a₂ fun y => k (x, y))

/-- Completeness of the basis: any function on finite types has a term, by its
    table. The term's size grows with `a.card`. -/
def ofFun {a b : Ty} (f : a.denote → b.denote) : Fn a b :=
  .comp (.pair .id .drop) (tab a fun x => const b (f x))

@[simp] theorem eval_const {a : Ty} : (b : Ty) → (v : b.denote) → (x : a.denote) →
    (const b v : Fn a b).eval x = v
  | .unit,     (),     _ => rfl
  | .sum b _,  .inl v, x => by simp [const, eval, eval_const b v x]
  | .sum _ c,  .inr v, x => by simp [const, eval, eval_const c v x]
  | .prod b c, (v, w), x => by simp [const, eval, eval_const b v x, eval_const c w x]

@[simp] theorem eval_tab : (a : Ty) → {c b : Ty} → (k : a.denote → Fn c b) →
    (x : a.denote) → (y : c.denote) → (tab a k).eval (x, y) = (k x).eval y
  | .unit,       _, _, _, (), _ => rfl
  | .sum a₁ _,   _, _, k, .inl x, y => by
      simp [tab, eval, eval_tab a₁ (fun x => k (.inl x)) x y]
  | .sum _ a₂,   _, _, k, .inr x, y => by
      simp [tab, eval, eval_tab a₂ (fun x => k (.inr x)) x y]
  | .prod a₁ a₂, c, _, k, (x₁, x₂), y => by
      have h₁ := eval_tab a₁ (c := .prod a₂ c) (fun x => tab a₂ fun y => k (x, y)) x₁ (x₂, y)
      have h₂ := eval_tab a₂ (fun y => k (x₁, y)) x₂ y
      simp only [tab, eval, assocR]
      exact h₁.trans h₂

theorem eval_ofFun {a b : Ty} (f : a.denote → b.denote) : (ofFun f).eval = f := by
  funext x
  simp only [ofFun, eval]
  exact (eval_tab a (c := .unit) (fun x => const b (f x)) x ()).trans
    (eval_const (a := .unit) b (f x) ())
end Fn


/-! ## 3. The kernel: four combinators

`loopD` is feedback through a register. There is no bare `loop` and no bare
`delay`, so a combinational cycle cannot be written. -/

inductive Machine : Ty → Ty → Type where
  | arr   {a b : Ty}     (f : Fn a b)                        : Machine a b
  | seq   {a b c : Ty}   (m : Machine a b) (n : Machine b c) : Machine a c
  | par   {a b c d : Ty} (m : Machine a b) (n : Machine c d)
          : Machine (.prod a c) (.prod b d)
  | loopD {a b : Ty} (s : Ty) (init : s.denote)
          (body : Machine (.prod a s) (.prod b s))           : Machine a b

infixr:55 " ⟫ " => Machine.seq
infixr:60 " ∥ " => Machine.par

namespace Machine

/-! ### Derived forms (the "build up" layer) -/

def delay (s : Ty) (init : s.denote) : Machine s s :=
  .loopD s init (.arr Fn.swap)

def mealy {i o : Ty} (s : Ty) (init : s.denote)
    (step : Fn (.prod i s) (.prod o s)) : Machine i o :=
  .loopD s init (.arr step)

/-- Moore: the output may look at the state only. -/
def moore {i o : Ty} (s : Ty) (init : s.denote)
    (next : Fn (.prod i s) s) (out : Fn s o) : Machine i o :=
  .loopD s init (.arr (.pair (.comp .snd out) next))

/-- Registered output: any machine followed by a one-step delay. -/
def registered {a b : Ty} (m : Machine a b) (init : b.denote) : Machine a b :=
  m ⟫ delay b init

/-- Feed the input forward alongside the output; the glue for cascades. -/
def withInput {a b : Ty} (m : Machine a b) : Machine a (.prod a b) :=
  .arr (.pair .id .id) ⟫ (.arr .id ∥ m)

/-- Cascade product (Krohn-Rhodes shape): `n` sees the input and `m`'s output. -/
def cascade {a b c : Ty} (m : Machine a b) (n : Machine (.prod a b) c) : Machine a c :=
  withInput m ⟫ n

-- TODO: setReset flip-flop, mod-n counter, DFA (= `Machine i .bit`), product of DFAs.


/-! ## 4. Semantics: every term IS a Mealy machine

The state type is computed from the syntax. No streams, no codata. -/

def stateTy {a b : Ty} : Machine a b → Ty
  | .arr _          => .unit
  | .seq m n        => .prod m.stateTy n.stateTy
  | .par m n        => .prod m.stateTy n.stateTy
  | .loopD s _ body => .prod s body.stateTy

def init {a b : Ty} : (m : Machine a b) → m.stateTy.denote
  | .arr _          => ()
  | .seq m n        => (m.init, n.init)
  | .par m n        => (m.init, n.init)
  | .loopD _ i body => (i, body.init)

/-- One clock tick: input and current state in, output and next state out. -/
def step {a b : Ty} : (m : Machine a b) → a.denote → m.stateTy.denote → b.denote × m.stateTy.denote
  | .arr f, x, _ => (f.eval x, ())
  -- Projections, not pair patterns: the elaborator does not unfold `stateTy`
  -- to see that the state is a pair, and `simp` unfolds this form cleanly.
  | .seq m n, x, st =>
      let r := m.step x st.1
      let q := n.step r.1 st.2
      (q.1, (r.2, q.2))
  | .par m n, x, st =>
      let r := m.step x.1 st.1
      let q := n.step x.2 st.2
      ((r.1, q.1), (r.2, q.2))
  | .loopD _ _ body, x, st =>
      let r := body.step (x, st.1) st.2
      (r.1.1, (r.1.2, r.2))

def runFrom {a b : Ty} (m : Machine a b) : m.stateTy.denote → List a.denote → List b.denote
  | _,  []      => []
  | st, x :: xs => let (y, st') := m.step x st; y :: runFrom m st' xs

/-- The simulator. Everything testable goes through this. -/
def run {a b : Ty} (m : Machine a b) (xs : List a.denote) : List b.denote :=
  m.runFrom m.init xs

theorem runFrom_length {a b : Ty} (m : Machine a b) (st : m.stateTy.denote)
    (xs : List a.denote) : (m.runFrom st xs).length = xs.length := by
  induction xs generalizing st with
  | nil => rfl
  | cons x xs ih => simp [runFrom, ih]

theorem run_length {a b : Ty} (m : Machine a b) (xs : List a.denote) :
    (m.run xs).length = xs.length := runFrom_length m _ xs

theorem runFrom_take {a b : Ty} (m : Machine a b) (st : m.stateTy.denote)
    (xs : List a.denote) (k : Nat) :
    (m.runFrom st xs).take k = m.runFrom st (xs.take k) := by
  induction xs generalizing st k with
  | nil => simp [runFrom]
  | cons x xs ih => cases k with
    | zero => simp [runFrom]
    | succ k => simp [runFrom, ih]

/-- Causality: the first `k` outputs depend only on the first `k` inputs. -/
theorem run_causal {a b : Ty} (m : Machine a b) (xs ys : List a.denote) (k : Nat)
    (h : xs.take k = ys.take k) : (m.run xs).take k = (m.run ys).take k := by
  simp [run, runFrom_take, h]

/-! ### Running example: detect two consecutive ones (docs/background.md)

The state is the previous input. The output is `input AND state`. -/

def twoOnes : Machine .bit .bit :=
  mealy .bit (Ty.ofBool false) <| Fn.ofFun fun v =>
    (Ty.ofBool (Ty.toBool v.1 && Ty.toBool v.2), v.1)

def bits (ns : List Nat) : List Ty.bit.denote := ns.map fun n => Ty.ofBool (n == 1)

#eval " ".intercalate <| (twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) = bits [0, 0, 1, 0, 0, 1, 1] := by
  decide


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
theorem decEq_correct {a b : Ty} (m n : Machine a b) : decEq m n = true ↔ m ≈ n := sorry


/-! ## 6. Laws  (workflow: state -> test with Plausible -> prove) -/

section Laws
variable {a a' b b' c d s t : Ty}

-- category
theorem seq_assoc (m : Machine a b) (n : Machine b c) (p : Machine c d) :
    (m ⟫ n) ⟫ p ≈ m ⟫ (n ⟫ p) :=
  TraceEq.of_map (fun s => (s.1.1, (s.1.2, s.2))) rfl
    (by intro s x; simp [step] <;> rfl)
theorem id_seq (m : Machine a b) : .arr .id ⟫ m ≈ m :=
  TraceEq.of_map (fun s => s.2) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)
theorem seq_id (m : Machine a b) : m ⟫ .arr .id ≈ m :=
  TraceEq.of_map (fun s => s.1) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)

-- pure parts fuse
theorem arr_seq_arr (f : Fn a b) (g : Fn b c) :
    (Machine.arr f ⟫ Machine.arr g) ≈ Machine.arr (.comp f g) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, Fn.eval] <;> rfl)
theorem arr_par_arr (f : Fn a b) (g : Fn c d) :
    (Machine.arr f ∥ Machine.arr g) ≈ Machine.arr (Fn.prodMap f g) :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, Fn.eval, Fn.prodMap] <;> rfl)
theorem arr_ext (f g : Fn a b) (h : f.eval = g.eval) : Machine.arr f ≈ Machine.arr g :=
  TraceEq.of_map (fun _ => ()) rfl
    (by intro s x; simp [step, h] <;> rfl)

-- parallel composition
theorem exchange (m : Machine a b) (m' : Machine b c) (n : Machine a' b') (n' : Machine b' d) :
    (m ∥ n) ⟫ (m' ∥ n') ≈ (m ⟫ m') ∥ (n ⟫ n') :=
  TraceEq.of_map (fun s => ((s.1.1, s.2.1), (s.1.2, s.2.2))) rfl
    (by intro s x; simp [step] <;> rfl)

-- feedback
theorem loop_tighten_left (h : Machine a' a) (i : s.denote) (f : Machine (.prod a s) (.prod b s)) :
    h ⟫ Machine.loopD s i f ≈ Machine.loopD s i ((h ∥ .arr .id) ⟫ f) :=
  TraceEq.of_map (fun st => (st.2.1, ((st.1, ()), st.2.2))) rfl
    (by intro st x; simp [step, Fn.eval] <;> rfl)
theorem loop_tighten_right (h : Machine b b') (i : s.denote) (f : Machine (.prod a s) (.prod b s)) :
    Machine.loopD s i f ⟫ h ≈ Machine.loopD s i (f ⟫ (h ∥ .arr .id)) :=
  TraceEq.of_map (fun st => (st.1.1, (st.1.2, (st.2, ())))) rfl
    (by intro st x; simp [step, Fn.eval] <;> rfl)
theorem loop_merge (i : s.denote) (j : t.denote)
    (f : Machine (.prod (.prod a s) t) (.prod (.prod b s) t)) :
    Machine.loopD s i (Machine.loopD t j f)
      ≈ Machine.loopD (.prod s t) (i, j) (.arr Fn.assocL ⟫ f ⟫ .arr Fn.assocR) :=
  TraceEq.of_map (fun st => ((st.1, st.2.1), ((), (st.2.2, ())))) rfl
    (by intro st x; simp [step, Fn.eval, Fn.assocL, Fn.assocR] <;> rfl)

-- registers
theorem delay_par_delay (i : s.denote) (j : t.denote) :
    (delay s i ∥ delay t j) ≈ delay (.prod s t) (i, j) :=
  TraceEq.of_map (fun st => ((st.1.1, st.2.1), ())) rfl
    (by intro st x; simp [step, delay, Fn.eval, Fn.swap] <;> rfl)

/-- Retiming: a register moves across a pure function if its initial value
    moves with it. Exact: no output is shifted. -/
theorem retime (f : Fn a b) (v : a.denote) :
    delay a v ⟫ Machine.arr f ≈ Machine.arr f ⟫ delay b (f.eval v) :=
  TraceEq.of_map (fun st => ((), (f.eval st.1.1, ()))) rfl
    (by intro st x; simp [step, delay, Fn.eval, Fn.swap] <;> rfl)

/-- State re-encoding: store `e r` in place of `r`. Only `d ∘ e = id` is
    needed, so the new register type may be larger than the old one. -/
theorem loop_reencode (e : Fn s t) (d : Fn t s) (hd : ∀ x, d.eval (e.eval x) = x)
    (i : s.denote) (f : Machine (.prod a s) (.prod b s)) :
    Machine.loopD s i f
      ≈ Machine.loopD t (e.eval i) ((.arr .id ∥ .arr d) ⟫ f ⟫ (.arr .id ∥ .arr e)) :=
  TraceEq.of_map (fun st => (e.eval st.1, (((), ()), (st.2, ((), ()))))) rfl
    (by intro st x; simp [step, Fn.eval, hd] <;> rfl)

-- TODO: Moore <-> Mealy conversion and `registered` shift outputs by one
--       step, so they need a "delayed equivalence" relation, not `≈`.
end Laws


/-! ## 7. Normal form: one register around one pure function -/

/-- The step function of a term, reified as a pure function term. -/
def stepFn {a b : Ty} (m : Machine a b) : Fn (.prod a m.stateTy) (.prod b m.stateTy) :=
  Fn.ofFun fun p => m.step p.1 p.2

theorem stepFn_eval {a b : Ty} (m : Machine a b) (x : a.denote) (st : m.stateTy.denote) :
    m.stepFn.eval (x, st) = m.step x st := by
  simp [stepFn, Fn.eval_ofFun]

def normalize {a b : Ty} (m : Machine a b) : Machine a b :=
  .loopD m.stateTy m.init (.arr m.stepFn)

theorem normalize_correct {a b : Ty} (m : Machine a b) : m.normalize ≈ m :=
  TraceEq.of_map (fun st => st.1) rfl
    (by intro st x; simp [step, normalize, stepFn_eval])

#eval " ".intercalate <| (twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1])).map (Ty.render .bit)

example : twoOnes.normalize.run (bits [0, 1, 1, 0, 1, 1, 1]) = twoOnes.run (bits [0, 1, 1, 0, 1, 1, 1]) := by
  decide

-- NOTE: `normalize` multiplies component state spaces. It is a target for
-- proofs and export, not something to run eagerly inside the optimizer.

end Machine


/-! ## 8. Optimizer interface -/

open Machine in
/-- A rewrite that carries its own soundness proof. -/
structure Pass where
  run   : {a b : Ty} → Machine a b → Machine a b
  sound : ∀ {a b : Ty} (m : Machine a b), run m ≈ m

def Pass.andThen (p q : Pass) : Pass where
  run   := fun m => q.run (p.run m)
  sound := fun m => Machine.TraceEq.trans (q.sound _) (p.sound m)

/-- Cost model. Start crude and target-neutral: register values plus term size.
    What "cheaper" means belongs to a target, so this should become a parameter. -/
def Machine.cost {a b : Ty} : Machine a b → Nat
  | .arr f          => f.size
  | .seq m n        => m.cost + n.cost
  | .par m n        => m.cost + n.cost
  | .loopD s _ body => s.card + body.cost

namespace Machine

def seqFuse {a b c : Ty} : Machine a b → Machine b c → Machine a c
  | .arr f, .arr g => .arr (.comp f g)
  | m, n => m ⟫ n

def parFuse {a b c d : Ty} : Machine a b → Machine c d → Machine (.prod a c) (.prod b d)
  | .arr f, .arr g => .arr (Fn.prodMap f g)
  | m, n => m ∥ n

/-- Merge adjacent pure parts, bottom-up. -/
def fuse {a b : Ty} : Machine a b → Machine a b
  | .arr f          => .arr f
  | .seq m n        => seqFuse m.fuse n.fuse
  | .par m n        => parFuse m.fuse n.fuse
  | .loopD s i body => .loopD s i body.fuse

theorem seqFuse_equiv {a b c : Ty} (m : Machine a b) (n : Machine b c) :
    seqFuse m n ≈ m ⟫ n := by
  unfold seqFuse; split
  · exact TraceEq.symm (arr_seq_arr _ _)
  · exact TraceEq.refl _

theorem parFuse_equiv {a b c d : Ty} (m : Machine a b) (n : Machine c d) :
    parFuse m n ≈ m ∥ n := by
  unfold parFuse; split
  · exact TraceEq.symm (arr_par_arr _ _)
  · exact TraceEq.refl _

theorem fuse_equiv {a b : Ty} : (m : Machine a b) → m.fuse ≈ m
  | .arr _          => TraceEq.refl _
  | .seq m n        => TraceEq.trans (seqFuse_equiv _ _) (seq_congr (fuse_equiv m) (fuse_equiv n))
  | .par m n        => TraceEq.trans (parFuse_equiv _ _) (par_congr (fuse_equiv m) (fuse_equiv n))
  | .loopD _ _ body => loopD_congr (fuse_equiv body)

end Machine

def fuseArr     : Pass := ⟨Machine.fuse, Machine.fuse_equiv⟩
def dropDeadReg : Pass := sorry   -- remove registers whose value never reaches an output
def minimize    : Pass := sorry   -- partition refinement on the normal form
-- A minimized machine may have any number `k` of states. Its state type is a
-- `k`-fold `sum` of `unit`, so no code goes unused.


/-! ## 9. Property testing: in `MealyKernelTest.lean` (needs Plausible). -/


/-! ## 10. Later: exporters (not needed for the single-focus plan)

def toAiger   {a b : Ty} (m : Machine a b) : String := sorry   -- normal form -> AND/latch netlist
def toAlloy   {a b : Ty} (m : Machine a b) : String := sorry
-/

end MealyKernel
