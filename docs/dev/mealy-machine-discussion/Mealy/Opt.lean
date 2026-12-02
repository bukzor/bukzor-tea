import Mealy.Normalize

namespace Mealy

/-! ## 8. Optimizer interface -/

open Machine in
/-- A rewrite that carries its own soundness proof. -/
structure Pass where
  run   : {a b : Ty} → Machine a b → Machine a b
  sound : ∀ {a b : Ty} (m : Machine a b), run m ≈ m

def Pass.andThen (p q : Pass) : Pass where
  run   := fun m => q.run (p.run m)
  sound := fun m => Machine.TraceEq.trans (q.sound _) (p.sound m)

/-- Wrap an unproved rewrite: keep its result only when `decEq` confirms it.
    This is how untrusted or external optimizers join the pipeline.
    Soundness rests on `decEq_correct`. -/
def Pass.checked (f : {a b : Ty} → Machine a b → Machine a b) : Pass where
  run   := fun m => if Machine.decEq (f m) m then f m else m
  sound := fun m => by
    show (if Machine.decEq (f m) m then f m else m) ≈ m
    split
    · next h => exact (Machine.decEq_correct _ _).1 h
    · exact Machine.TraceEq.refl m

/-- What "cheaper" means is the target's business, so it is a parameter. -/
structure CostModel where
  fn  : {a b : Ty} → Fn a b → Nat
  reg : Ty → Nat

/-- Term size and register cardinality. Commits to no target. -/
def CostModel.size : CostModel := ⟨Fn.size, Ty.card⟩

def Machine.cost (c : CostModel) {a b : Ty} : Machine a b → Nat
  | .arr f          => c.fn f
  | .seq m n        => m.cost c + n.cost c
  | .par m n        => m.cost c + n.cost c
  | .loopD s _ body => c.reg s + body.cost c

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

/-- `loopD s i body` without its register: `body` reads the constant `i` in
    place of the register, and its next-state output is dropped. Untrusted:
    this is `≈ loopD s i body` only when the register's value never reaches an
    output, and nothing here checks that. -/
def dropReg {a b : Ty} (s : Ty) (i : s.denote) (body : Machine (.prod a s) (.prod b s)) :
    Machine a b :=
  .arr (.pair .id (Fn.const s i)) ⟫ body ⟫ .arr .fst

/-- Remove dead registers, bottom-up. At each `loopD`, `dropReg` is kept only
    where `decEq` confirms it, so a refused rewrite leaves the others. -/
def dropDead {a b : Ty} : Machine a b → Machine a b
  | .arr f          => .arr f
  | .seq m n        => m.dropDead ⟫ n.dropDead
  | .par m n        => m.dropDead ∥ n.dropDead
  | .loopD s i body =>
      let body' := body.dropDead
      if decEq (dropReg s i body') (.loopD s i body') then dropReg s i body'
      else .loopD s i body'

theorem dropDead_equiv {a b : Ty} : (m : Machine a b) → m.dropDead ≈ m
  | .arr _          => TraceEq.refl _
  | .seq m n        => seq_congr (dropDead_equiv m) (dropDead_equiv n)
  | .par m n        => par_congr (dropDead_equiv m) (dropDead_equiv n)
  | .loopD s i body => by
      have h := loopD_congr (s := s) (i := i) (dropDead_equiv body)
      simp only [dropDead]
      split
      · next hc => exact TraceEq.trans (decEq_sound hc) h
      · exact h

/-- A code with `k` values: a `k`-fold `sum` of `unit`. `enum 0` is `unit`,
    since every code has a value. -/
def _root_.Mealy.Ty.enum : Nat → Ty
  | 0 | 1 => .unit
  | k + 1 => .sum .unit (Ty.enum k)

/-- The states reachable from `seen`, breadth first. `fuel` bounds the rounds;
    each round adds a state or stops. -/
def reachLoop {a b : Ty} (m : Machine a b) :
    Nat → (frontier seen : List m.stateTy.denote) → List m.stateTy.denote
  | 0, _, seen => seen
  | fuel + 1, frontier, seen =>
      let next := ((frontier.flatMap fun s => a.elems.map fun x => (m.step x s).2).eraseDups).filter
        (· ∉ seen)
      if next.isEmpty then seen else reachLoop m fuel next (seen ++ next)

/-- Number each element of `xs` by where its key first appears among the keys. -/
private def numberBy {α κ : Type} [BEq κ] (xs : List α) (key : α → κ) : List Nat :=
  let keys := xs.map key
  keys.map keys.eraseDups.idxOf

/-- Partition refinement. `cls` numbers the states of `reach`, in order. Each
    round splits states of one class that step into different classes on some
    input; it stops when no class splits. -/
def refineLoop {a b : Ty} (m : Machine a b) (reach : List m.stateTy.denote) :
    Nat → List Nat → List Nat
  | 0, cls => cls
  | fuel + 1, cls =>
      let classOf s := cls.getD (reach.idxOf s) 0
      let cls' := numberBy reach fun s => (classOf s, a.elems.map fun x => classOf (m.step x s).2)
      if cls'.eraseDups.length == cls.eraseDups.length then cls else refineLoop m reach fuel cls'

/-- `m` as a Mealy machine with one state per class of the coarsest partition
    of its reachable states that the step function respects: states in one
    class give equal outputs and step into equal classes on every input.
    Untrusted: nothing here shows the result `≈ m`. -/
def minimal {a b : Ty} (m : Machine a b) : Machine a b :=
  let reach := reachLoop m m.stateTy.card [m.init] [m.init]
  let cls := refineLoop m reach reach.length
    (numberBy reach fun s => a.elems.map fun x => (m.step x s).1)
  let k := cls.eraseDups.length
  let code (s : m.stateTy.denote) : (Ty.enum k).denote :=
    (Ty.enum k).elems.getD (cls.getD (reach.idxOf s) 0) (Ty.enum k).default
  let rep (v : (Ty.enum k).denote) : m.stateTy.denote :=
    reach.getD (cls.idxOf ((Ty.enum k).elems.idxOf v)) m.init
  mealy (Ty.enum k) (code m.init) <| Fn.ofFun fun p =>
    let r := m.step p.1 (rep p.2)
    (r.1, code r.2)

end Machine

def fuseArr     : Pass := ⟨Machine.fuse, Machine.fuse_equiv⟩
def dropDeadReg : Pass := ⟨Machine.dropDead, Machine.dropDead_equiv⟩
def minimize    : Pass := sorry   -- partition refinement on the normal form
-- A minimized machine may have any number `k` of states. Its state type is a
-- `k`-fold `sum` of `unit`, so no code goes unused.


/-! ## 10. Later: exporters (not needed for the single-focus plan)

def toAiger   {a b : Ty} (m : Machine a b) : String := sorry   -- normal form -> AND/latch netlist
def toAlloy   {a b : Ty} (m : Machine a b) : String := sorry
-/

end Mealy
