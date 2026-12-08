/-
MealyTest.lean  --  The test library; `lake test` builds it. Each `#eval` below
tests one law of `Mealy/Laws.lean` on random cases, and a failing law fails the
build with a counterexample. The last replays the traces under `/spec/`. See
CLAUDE.md.
-/
import Mealy
import Plausible
import TeaTrace.Spec

namespace Mealy

open Plausible

/-! ## 9. Property testing

Laws quantify over typed terms, so generators are indexed by the types. -/

def genVal (t : Ty) : Gen t.denote :=
  Gen.oneOfWithDefault (pure default) (t.elems.map pure)

/-- `size` bounds the nesting depth. At size 1 a type has at most 4 values. -/
def genTy : (size : Nat) → Gen Ty
  | 0 => Gen.oneOfWithDefault (pure .unit) [pure .unit, pure .bit]
  | n + 1 => Gen.oneOfWithDefault (pure .unit)
      [pure .unit, pure .bit,
       do pure (.sum (← genTy n) (← genTy n)),
       do pure (.prod (← genTy n) (← genTy n))]

/-- A uniformly random function, as a table over `a.elems`. -/
def genTable (a b : Ty) : Gen (a.denote → b.denote) := do
  let table := a.elems.zip (← a.elems.mapM fun _ => genVal b)
  pure fun x => ((table.find? (·.1 == x)).map (·.2)).getD default

/-- `size` bounds the nesting of `comp`, `pair`, and `case` above the leaves,
    which are random tables built by `Fn.ofFun`. -/
def genFn (a b : Ty) : (size : Nat) → Gen (Fn a b)
  | 0 => Fn.ofFun <$> genTable a b
  | n + 1 => Gen.oneOfWithDefault (Fn.ofFun <$> genTable a b) <|
      [Fn.ofFun <$> genTable a b,
       do let m ← genTy 1; pure (.comp (← genFn a m n) (← genFn m b n))]
      ++ (match b with
          | .unit => [pure .drop]
          | .sum b₁ b₂ => [do pure (.comp (← genFn a b₁ n) .inl),
                           do pure (.comp (← genFn a b₂ n) .inr)]
          | .prod b₁ b₂ => [do pure (.pair (← genFn a b₁ n) (← genFn a b₂ n))])
      ++ (match a with
          | .unit => []
          | .sum a₁ a₂ => [do pure (.case (← genFn a₁ b n) (← genFn a₂ b n))]
          | .prod a₁ a₂ => [do pure (.comp .fst (← genFn a₁ b n)),
                            do pure (.comp .snd (← genFn a₂ b n))])

/-- `size` bounds the nesting of combinators. Register types have size 1, to
    keep state types tiny. -/
def genTerm (a b : Ty) : (size : Nat) → Gen (Term a b)
  | 0 => .arr <$> genFn a b 1
  | n + 1 => Gen.oneOfWithDefault (.arr <$> genFn a b 1) <|
      [.arr <$> genFn a b 1,
       do let m ← genTy 1; pure (.seq (← genTerm a m n) (← genTerm m b n)),
       do let s ← genTy 1
          pure (.loopD s (← genVal s) (← genTerm (.prod a s) (.prod b s) n))]
      ++ (match a, b with
          | .prod a₁ a₂, .prod b₁ b₂ =>
              [do pure (.par (← genTerm a₁ b₁ n) (← genTerm a₂ b₂ n))]
          | _, _ => [])

/-- A random encoding `e` of `s` with a left inverse `d`. -/
def genRetract (s : Ty) : Gen ((t : Ty) × Fn s t × Fn t s) := do
  let u ← genTy 1
  Gen.oneOfWithDefault (pure ⟨s, .id, .id⟩)
    [do pure ⟨.sum s u, .inl, .case .id (← genFn u s 1)⟩,
     do pure ⟨.prod s u, .pair .id (← genFn s u 1), .fst⟩]

/-- One random instance of a law: its two sides, at the types it chose. -/
structure LawCase where
  a : Ty
  b : Ty
  lhs : Term a b
  rhs : Term a b

/-- Test a law: on each of `trials` random cases, run both sides on `inputs`
    random input lists of length up to 12. Throws on the first disagreement,
    which fails the build of an `#eval`. Every run draws the same cases: the
    generator is seeded with `seed` first, so a failure reproduces on rerun. -/
def checkLaw (name : String) (gen : Gen LawCase) (trials : Nat := 200)
    (inputs : Nat := 4) (seed : Nat := 0) : IO Unit := do
  IO.setRandSeed seed
  for trial in [0:trials] do
    let c ← Gen.run gen 0
    for _ in [0:inputs] do
      let xs ← Gen.run (do
        let len ← Gen.choose Nat 0 12 (by decide)
        (List.range len).mapM fun _ => genVal c.a) 0
      let (l, r) := (c.lhs.run xs, c.rhs.run xs)
      unless l == r do
        let fmt (t : Ty) (vs : List t.denote) := " ".intercalate (vs.map (Ty.render t))
        throw <| IO.userError s!"{name} failed on trial {trial}\n  input: {fmt c.a xs}\
          \n  lhs:   {fmt c.b l}\n  rhs:   {fmt c.b r}"
  IO.println s!"{name}: {trials} cases × {inputs} inputs agree"

-- TODO: shrinking for `Term` (drop a combinator, shrink a state type), so that
--       counterexamples come back as small machines.

/-! ## The laws of `Mealy/Laws.lean` -/

open Term

#eval checkLaw "seq_assoc" do
  let (a, b, c, d) := (← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1)
  let m ← genTerm a b 2; let n ← genTerm b c 2; let p ← genTerm c d 2
  pure ⟨a, d, (m ⟫ n) ⟫ p, m ⟫ (n ⟫ p)⟩

#eval checkLaw "id_seq" do
  let (a, b) := (← genTy 1, ← genTy 1)
  let m ← genTerm a b 2
  pure ⟨a, b, .arr .id ⟫ m, m⟩

#eval checkLaw "seq_id" do
  let (a, b) := (← genTy 1, ← genTy 1)
  let m ← genTerm a b 2
  pure ⟨a, b, m ⟫ .arr .id, m⟩

#eval checkLaw "arr_seq_arr" do
  let (a, b, c) := (← genTy 1, ← genTy 1, ← genTy 1)
  let f ← genFn a b 2; let g ← genFn b c 2
  pure ⟨a, c, .arr f ⟫ .arr g, .arr (.comp f g)⟩

#eval checkLaw "arr_par_arr" do
  let (a, b, c, d) := (← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1)
  let f ← genFn a b 2; let g ← genFn c d 2
  pure ⟨.prod a c, .prod b d, .arr f ∥ .arr g, .arr (Fn.prodMap f g)⟩

-- The hypothesis `f.eval = g.eval` holds by `Fn.eval_ofFun`.
#eval checkLaw "arr_ext" do
  let (a, b) := (← genTy 1, ← genTy 1)
  let f ← genFn a b 2
  pure ⟨a, b, .arr f, .arr (Fn.ofFun f.eval)⟩

#eval checkLaw "exchange" do
  let (a, b, c) := (← genTy 1, ← genTy 1, ← genTy 1)
  let (a', b', d) := (← genTy 1, ← genTy 1, ← genTy 1)
  let m ← genTerm a b 1; let m' ← genTerm b c 1
  let n ← genTerm a' b' 1; let n' ← genTerm b' d 1
  pure ⟨.prod a a', .prod c d, (m ∥ n) ⟫ (m' ∥ n'), (m ⟫ m') ∥ (n ⟫ n')⟩

#eval checkLaw "par_unit_left" do
  let (a, b) := (← genTy 1, ← genTy 1)
  let m ← genTerm a b 2
  pure ⟨.prod .unit a, b, (.arr .id ∥ m) ⟫ .arr .snd, .arr .snd ⟫ m⟩

#eval checkLaw "par_unit_right" do
  let (a, b) := (← genTy 1, ← genTy 1)
  let m ← genTerm a b 2
  pure ⟨.prod a .unit, b, (m ∥ .arr .id) ⟫ .arr .fst, .arr .fst ⟫ m⟩

#eval checkLaw "par_assoc" do
  let (a, b, a', b', c, d) := (← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1)
  let m ← genTerm a b 1; let n ← genTerm a' b' 1; let p ← genTerm c d 1
  pure ⟨.prod (.prod a a') c, .prod b (.prod b' d),
    ((m ∥ n) ∥ p) ⟫ .arr Fn.assocR, .arr Fn.assocR ⟫ (m ∥ (n ∥ p))⟩

#eval checkLaw "par_swap" do
  let (a, b, a', b') := (← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1)
  let m ← genTerm a b 2; let n ← genTerm a' b' 2
  pure ⟨.prod a a', .prod b' b, (m ∥ n) ⟫ .arr Fn.swap, .arr Fn.swap ⟫ (n ∥ m)⟩

#eval checkLaw "swap_swap" do
  let (a, b) := (← genTy 1, ← genTy 1)
  pure ⟨.prod a b, .prod a b, .arr Fn.swap ⟫ .arr Fn.swap, .arr .id⟩

#eval checkLaw "loop_tighten_left" do
  let (a', a, b, s) := (← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1)
  let h ← genTerm a' a 2; let i ← genVal s
  let f ← genTerm (.prod a s) (.prod b s) 2
  pure ⟨a', b, h ⟫ loopD s i f, loopD s i ((h ∥ .arr .id) ⟫ f)⟩

#eval checkLaw "loop_tighten_right" do
  let (a, b, b', s) := (← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1)
  let h ← genTerm b b' 2; let i ← genVal s
  let f ← genTerm (.prod a s) (.prod b s) 2
  pure ⟨a, b', loopD s i f ⟫ h, loopD s i (f ⟫ (h ∥ .arr .id))⟩

#eval checkLaw "loop_merge" do
  let (a, b, s, t) := (← genTy 1, ← genTy 1, ← genTy 1, ← genTy 1)
  let i ← genVal s; let j ← genVal t
  let f ← genTerm (.prod (.prod a s) t) (.prod (.prod b s) t) 2
  pure ⟨a, b, loopD s i (loopD t j f),
    loopD (.prod s t) (i, j) (.arr Fn.assocL ⟫ f ⟫ .arr Fn.assocR)⟩

#eval checkLaw "delay_par_delay" do
  let (s, t) := (← genTy 1, ← genTy 1)
  let i ← genVal s; let j ← genVal t
  pure ⟨.prod s t, .prod s t, delay s i ∥ delay t j, delay (.prod s t) (i, j)⟩

#eval checkLaw "retime" do
  let (a, b) := (← genTy 1, ← genTy 1)
  let f ← genFn a b 2; let v ← genVal a
  pure ⟨a, b, delay a v ⟫ .arr f, .arr f ⟫ delay b (f.eval v)⟩

#eval checkLaw "retime_mealy" do
  let (a, b, s) := (← genTy 1, ← genTy 1, ← genTy 1)
  let f ← genFn (.prod a s) (.prod b s) 2; let v ← genVal a; let i ← genVal s
  let r := f.eval (v, i)
  pure ⟨a, b, delay a v ⟫ mealy s i f, mealy s r.2 f ⟫ delay b r.1⟩

-- The hypothesis `d.eval (e.eval x) = x` holds by construction in `genRetract`.
#eval checkLaw "loop_reencode" do
  let (a, b, s) := (← genTy 1, ← genTy 1, ← genTy 1)
  let ⟨t, e, d⟩ ← genRetract s
  let i ← genVal s
  let f ← genTerm (.prod a s) (.prod b s) 2
  pure ⟨a, b, loopD s i f,
    loopD t (e.eval i) ((.arr .id ∥ .arr d) ⟫ f ⟫ (.arr .id ∥ .arr e))⟩

end Mealy

/-! ## The traces under `/spec/`

Each is replayed against the program it is of (`TeaTrace/Spec.lean`), and a
trace that does not replay fails the build. Lake does not track the traces: one
changed is replayed once this file or one it imports is rebuilt. -/

#eval TeaTrace.replaySpec
