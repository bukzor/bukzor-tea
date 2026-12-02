import Mealy.Ty

/-! # Pure (memoryless) functions, as data

The terms of a distributive category: products, sums, and distribution of one
over the other. Being data is what lets an optimizer inspect, compare, and
rewrite the memoryless part. The basis is complete (`ofFun`), so no primitive
operations are needed. -/

namespace Mealy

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

namespace Fn

def eval {a b : Ty} : Fn a b → a.denote → b.denote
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
def size {a b : Ty} : Fn a b → Nat
  | .comp f g | .pair f g | .case f g => f.size + g.size + 1
  | _ => 1

/-! ## Wiring -/

def swap {a b : Ty} : Fn (.prod a b) (.prod b a) := .pair .snd .fst
def prodMap {a b c d : Ty} (f : Fn a b) (g : Fn c d) : Fn (.prod a c) (.prod b d) :=
  .pair (.comp .fst f) (.comp .snd g)
def assocL {a b c : Ty} : Fn (.prod a (.prod b c)) (.prod (.prod a b) c) :=
  .pair (.pair .fst (.comp .snd .fst)) (.comp .snd .snd)
def assocR {a b c : Ty} : Fn (.prod (.prod a b) c) (.prod a (.prod b c)) :=
  .pair (.comp .fst .fst) (.pair (.comp .fst .snd) .snd)

/-! ## Completeness: every function on finite types has a term -/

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

/-- A term for any function, by its table. Its size grows with `a.card`. -/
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

@[simp] theorem eval_ofFun {a b : Ty} (f : a.denote → b.denote) (x : a.denote) :
    (ofFun f).eval x = f x := by
  simp only [ofFun, eval]
  exact (eval_tab a (c := .unit) (fun x => const b (f x)) x ()).trans
    (eval_const (a := .unit) b (f x) ())

/-- Extensional equality of pure functions is decidable: enumerate the inputs. -/
def beq {a b : Ty} (f g : Fn a b) : Bool := a.elems.all fun x => f.eval x == g.eval x

end Fn
end Mealy
