/-
  MealyBasis.lean — skeleton, not muscle.

  Core idea: Mealy machines as a tiny typed algebra
    finite types  +  total combinational functions  +  one stateful primitive (`fb`)
    +  sequential / parallel wiring.

  Status: UNTESTED sketch. Expect small elaboration errors. `sorry` = proof obligation,
  `TODO` = missing design or code. Written for a recent Lean 4 toolchain.

  Suggested project setup (Lake):
    - core file: this one, no dependencies
    - property testing: add the `plausible` package (or get it via Mathlib), then
      uncomment the generator section near the bottom.
-/

namespace MealyBasis

/-! ## 1. Finite data universe

Types are *codes* (`Ty`), not Lean types, so we can enumerate them, generate random
machines over them, and emit hardware/C from them later. -/

inductive Ty : Type
  | unit : Ty
  | sum  : Ty → Ty → Ty
  | prod : Ty → Ty → Ty
  deriving DecidableEq, Repr

namespace Ty

/-- Meaning of a code. -/
@[reducible] def denote : Ty → Type
  | unit     => Unit
  | sum a b  => a.denote ⊕ b.denote
  | prod a b => a.denote × b.denote

abbrev bool : Ty := sum unit unit            -- inl () = false, inr () = true
abbrev bits : Nat → Ty
  | 0     => unit
  | n + 1 => prod bool (bits n)

-- TODO: finiteness and decidable equality *by recursion on the code*.
-- These are what make bisimulation checking and exhaustive testing possible.
def fintype : (t : Ty) → Fintype t.denote := sorry
def decEq   : (t : Ty) → DecidableEq t.denote := sorry

end Ty

/-! ## 2. Combinational language (total, first-order, finite)

Kept deep (syntax) on purpose: this is what a BDD/SMT/codegen backend will consume. -/

inductive Comb : Ty → Ty → Type
  | id    {a : Ty}       : Comb a a
  | comp  {a b c : Ty}   : Comb a b → Comb b c → Comb a c
  | par   {a b c d : Ty} : Comb a b → Comb c d → Comb (.prod a c) (.prod b d)
  | dup   {a : Ty}       : Comb a (.prod a a)
  | fst   {a b : Ty}     : Comb (.prod a b) a
  | snd   {a b : Ty}     : Comb (.prod a b) b
  | inl   {a b : Ty}     : Comb a (.sum a b)
  | inr   {a b : Ty}     : Comb b (.sum a b)
  | case  {a b c : Ty}   : Comb a c → Comb b c → Comb (.sum a b) c
  | distr {a b c : Ty}   : Comb (.prod (.sum a b) c) (.sum (.prod a c) (.prod b c))
  | const {a b : Ty}     : b.denote → Comb a b

namespace Comb

def eval : {a b : Ty} → Comb a b → a.denote → b.denote
  | _, _, .id        => fun x => x
  | _, _, .comp f g  => fun x => g.eval (f.eval x)
  | _, _, .par f g   => fun (x, y) => (f.eval x, g.eval y)
  | _, _, .dup       => fun x => (x, x)
  | _, _, .fst       => fun (x, _) => x
  | _, _, .snd       => fun (_, y) => y
  | _, _, .inl       => Sum.inl
  | _, _, .inr       => Sum.inr
  | _, _, .case f g  => Sum.elim f.eval g.eval
  | _, _, .distr     => fun (s, c) =>
      match s with
      | .inl a => .inl (a, c)
      | .inr b => .inr (b, c)
  | _, _, .const v   => fun _ => v

/-- Derived. -/
def swap {a b : Ty} : Comb (.prod a b) (.prod b a) := .comp .dup (.par .snd .fst)

-- TODO: assoc / reassoc / unitors — needed by `flatten` below.
-- TODO: `and`, `or`, `not`, `ite`, equality, small arithmetic on `bits n`.
-- TODO: a size/cost measure on `Comb` (for the structural optimizer).
-- TODO: `Comb.simp : Comb a b → Comb a b` with `eval (simp f) = eval f` (sorry for now).

end Comb

/-! ## 3. Machine syntax

The ONLY stateful primitive is `fb`: a body machine whose second input/output wire is a
state wire, fed back with one step of delay, starting at `init`.
Guardedness (no combinational loops) holds by construction — no side condition. -/

inductive M : Ty → Ty → Type
  | lift {a b : Ty}     : Comb a b → M a b
  | seq  {a b c : Ty}   : M a b → M b c → M a c
  | par  {a b c d : Ty} : M a b → M c d → M (.prod a c) (.prod b d)
  | fb   {i o : Ty}     : (s : Ty) → s.denote → M (.prod i s) (.prod o s) → M i o

infixr:60 " ⋙ " => M.seq
infixr:70 " ⊠ " => M.par

/-! ## 4. Operational semantics (explicit state; this is what we execute and compile) -/

section Operational
variable {a b : Ty}

def M.State : M a b → Type
  | .lift _    => Unit
  | .seq m n   => m.State × n.State
  | .par m n   => m.State × n.State
  | .fb s _ m  => s.denote × m.State

def M.init : (m : M a b) → m.State
  | .lift _    => ()
  | .seq m n   => (m.init, n.init)
  | .par m n   => (m.init, n.init)
  | .fb _ c m  => (c, m.init)

def M.step : (m : M a b) → m.State → a.denote → m.State × b.denote
  | .lift c, (), x => ((), c.eval x)
  | .seq m n, (sm, sn), x =>
      let (sm', y) := m.step sm x
      let (sn', z) := n.step sn y
      ((sm', sn'), z)
  | .par m n, (sm, sn), (x, y) =>
      let (sm', x') := m.step sm x
      let (sn', y') := n.step sn y
      ((sm', sn'), (x', y'))
  | .fb _ _ m, (r, ms), x =>
      let (ms', (y, r')) := m.step ms (x, r)
      ((r', ms'), y)

def M.runFrom (m : M a b) (s : m.State) : List a.denote → List b.denote
  | []      => []
  | x :: xs =>
      let (s', y) := m.step s x
      y :: m.runFrom s' xs

def M.run (m : M a b) : List a.denote → List b.denote := m.runFrom m.init

-- TODO: `instance : Fintype m.State` and `DecidableEq m.State` by recursion on `m`.
-- TODO: `M.numStateBits : M a b → Nat` (for encoding / cost estimates).

end Operational

/-! ## 5. Behavioural equivalence

Denotation = the prefix-to-output function `run`. Two machines are equivalent iff they
agree on every finite input list. No coinduction needed; laws are proved by induction on
the list, generalising over states (see `runFrom`). -/

section Equiv
variable {a b : Ty}

def BehEq (m n : M a b) : Prop := ∀ xs, m.run xs = n.run xs
infix:50 " ≋ " => BehEq

theorem BehEq.refl  (m : M a b) : m ≋ m := fun _ => rfl
theorem BehEq.symm  {m n : M a b} : m ≋ n → n ≋ m := fun h xs => (h xs).symm
theorem BehEq.trans {m n k : M a b} : m ≋ n → n ≋ k → m ≋ k :=
  fun h₁ h₂ xs => (h₁ xs).trans (h₂ xs)

end Equiv

/-! ## 6. Derived forms -/

namespace M
variable {i o : Ty}

/-- Unit delay: emits the stored value, stores the current input. -/
def delay (s : Ty) (c : s.denote) : M s s :=
  .fb s c (.lift Comb.swap)

/-- A Mealy machine is `fb` over a *combinational* body. -/
def mealy (s : Ty) (s₀ : s.denote) (f : Comb (.prod i s) (.prod o s)) : M i o :=
  .fb s s₀ (.lift f)

/-- Moore: output `g` reads only the state. -/
def moore (s : Ty) (s₀ : s.denote) (g : Comb s o) (t : Comb (.prod i s) s) : M i o :=
  mealy s s₀ (.comp .dup (.par (.comp .snd g) t))

-- TODO: counters, shift registers, flip-flops built from `delay`/`mealy`.
-- TODO: registered-output wrapper: `m ⋙ delay o c₀` and its relation to Moore.

end M

/-! ## 7. Laws  (state each, TEST it, then prove it)

Workflow per law: (1) write the statement with `sorry`; (2) run the property test;
(3) only then spend time on the proof.
Each law is intended to become a rewrite rule for the structural optimizer. -/

section Laws
variable {a b c d : Ty}

theorem Comb.eval_comp (f : Comb a b) (g : Comb b c) :
    (f.comp g).eval = fun x => g.eval (f.eval x) := rfl

theorem lift_comp (f : Comb a b) (g : Comb b c) :
    (M.lift f ⋙ M.lift g) ≋ M.lift (f.comp g) := sorry

theorem seq_assoc (m : M a b) (n : M b c) (k : M c d) :
    ((m ⋙ n) ⋙ k) ≋ (m ⋙ (n ⋙ k)) := sorry

theorem par_seq_interchange {a' b' c' : Ty}
    (m₁ : M a b) (n₁ : M b c) (m₂ : M a' b') (n₂ : M b' c') :
    ((m₁ ⋙ n₁) ⊠ (m₂ ⋙ n₂)) ≋ ((m₁ ⊠ m₂) ⋙ (n₁ ⊠ n₂)) := sorry

/-- Retiming: a register can move across pure logic if its initial value moves too. -/
theorem retime (f : Comb a b) (c : a.denote) :
    (M.lift f ⋙ M.delay b (f.eval c)) ≋ (M.delay a c ⋙ M.lift f) := sorry

-- Congruences. NOTE: `fb_congr` is where trace equivalence *from init* gets awkward —
-- the induction needs a statement about arbitrary reachable states. Expect to prove it
-- via a bisimulation (section 9), then derive `BehEq` from it.
theorem seq_congr {m m' : M a b} {n n' : M b c} : m ≋ m' → n ≋ n' → (m ⋙ n) ≋ (m' ⋙ n') := sorry
theorem par_congr {m m' : M a b} {n n' : M c d} : m ≋ m' → n ≋ n' → (m ⊠ n) ≋ (m' ⊠ n') := sorry
theorem fb_congr {i o s : Ty} (c : s.denote) {m m' : M (.prod i s) (.prod o s)} :
    m ≋ m' → M.fb s c m ≋ M.fb s c m' := sorry

-- TODO: trace laws — sliding, vanishing, yanking, superposing — as `fb` equations.
-- TODO: delay laws beyond `retime` (e.g. delay of a constant stream).

end Laws

/-! ## 8. Normal form: every machine is one transition function plus one state -/

structure Flat (i o : Ty) where
  S    : Ty
  init : S.denote
  f    : Comb (.prod i S) (.prod o S)

def Flat.toM {i o : Ty} (n : Flat i o) : M i o := M.mealy n.S n.init n.f

/-- Flattening. The `Comb` wiring (reassociation/swaps) is the tedious part. -/
def M.flatten {a b : Ty} : M a b → Flat a b
  | .lift c    => ⟨.unit, (), .par c .id⟩                  -- TODO: check wiring
  | .seq m n   => sorry  -- TODO: state = prod m.S n.S; thread m's output into n; needs assoc
  | .par m n   => sorry  -- TODO: state = prod m.S n.S; needs a 4-way shuffle
  | .fb s c m  => sorry  -- TODO: state = prod s m.S; needs a shuffle

/-- THE main theorem. Everything downstream (minimise, re-encode, codegen) hangs off it. -/
theorem M.flatten_correct {a b : Ty} (m : M a b) : m ≋ m.flatten.toM := sorry

-- TODO: lazy / symbolic flattening: full flattening is where state explosion happens.
--       Plan: flatten only selected subterms; keep the transition function in BDD form.

/-! ## 9. Certificates: untrusted optimizer, trusted checker -/

section Certs
variable {a b : Ty}

/-- A bisimulation between the operational states of two machines. -/
structure Bisim (m n : M a b) where
  R    : m.State → n.State → Prop
  init : R m.init n.init
  step : ∀ s t x, R s t →
           (m.step s x).2 = (n.step t x).2 ∧ R (m.step s x).1 (n.step t x).1

theorem Bisim.sound {m n : M a b} : Bisim m n → m ≋ n := sorry

/-- What an optimizer must hand back. The optimizer itself can be arbitrary code
    (even external); only this type is trusted. -/
structure Opt (m : M a b) where
  out  : M a b
  cert : Bisim m out

def Optimizer : Type := ∀ {a b : Ty} (m : M a b), Opt m

-- TODO: a *decidable* certificate for finite machines: relation as a `Finset` of state pairs,
--       checked by enumeration, soundness proved once. Needs `Fintype m.State`.
-- TODO: certificates for structural rewrites (a `Rewrite` type pairing a rule with its proof).
-- TODO: minimisation by partition refinement producing a `Bisim` (untrusted, any language).

end Certs

/-! ## 10. Backends (stubs: shape only) -/

-- TODO: `Comb.toC : Comb a b → String` and `Flat.emitC : Flat a b → String`
--       (direct-coded states vs. table-driven; benchmark both early).
-- TODO: `Flat.toVerilog` / CIRCT (`comb`, `seq`, `hw`) emission: `Comb` ≈ comb, `delay` ≈ seq.compreg.
-- TODO: `Flat.toTLA`, `Flat.toAlloy` for external checking if/when wanted.
-- TODO: parallel execution via composing per-symbol transition functions (scan formulation).

/-! ## 11. Examples (smoke tests) -/

section Examples
open Ty

def ff : bool.denote := .inl ()
def tt : bool.denote := .inr ()

/-- and(i, s) over `bool × bool`. -/
def andC : Comb (.prod bool bool) bool :=
  .comp .distr (.case (.const ff) .snd)

/-- "11" detector: state = previous bit; output = input ∧ previous; new state = input. -/
def detect11 : M bool bool :=
  M.mealy bool ff (.comp .dup (.par andC .fst))

-- Expected: [ff, tt, ff, ff, tt, tt]
#eval detect11.run [tt, tt, ff, tt, tt, tt]

-- TODO: toggle flip-flop, 2-bit counter, edge detector, Moore version of detect11.
-- TODO: prove `detect11 ≋ (moore-form)` once Moore/Mealy conversion is stated.
end Examples

/-! ## 12. Property testing plan (uncomment once `plausible` is a dependency)

The hard part is generators, not laws. Plan:
  * Fix a small menu of wire types (`unit`, `bool`, `bits 2`, `prod bool bool`).
  * `genComb (a b : Ty) (fuel : Nat) : Gen (Comb a b)` — random composition of the base
    combinators; guarantee totality by construction.
  * `genM (a b : Ty) (fuel : Nat) : Gen (M a b)` — `lift`, `seq` through a random middle type,
    `par`, and `fb` with a small state type.
  * Inputs: `Gen (List a.denote)` of short lists (length ≤ 8 is plenty for tiny machines).
  * Compare by `run` on random inputs, NEVER by structural equality.

  Example target:
    example : ∀ (m : M bool bool) (n : M bool bool) (k : M bool bool) (xs : List bool.denote),
        ((m ⋙ n) ⋙ k).run xs = (m ⋙ (n ⋙ k)).run xs := by plausible
-/

/-! ## Roadmap (in order)

 1. Fill `Ty.fintype`/`decEq`; get section 4 + the example compiling and `#eval`-ing.
 2. Write generators; run property tests over every law in section 7; fix false statements.
 3. Prove laws via `runFrom` lemmas (induction on the input list, generalising the state).
 4. Prove `Bisim.sound`; derive congruences (esp. `fb_congr`) through it.
 5. Define the wiring library (assoc/shuffles) and `flatten`; prove `flatten_correct`.
 6. Decidable bisimulation checker for finite machines; wire in an untrusted minimiser.
 7. First codegen (C), plus a small benchmark against a table-driven variant.
 8. Only then: SMT/ABC/TLA+/CIRCT backends, e-graph structural optimizer.
-/

end MealyBasis
