import Mealy.Normalize

/-! # Optimizer interface -/

namespace Mealy

open Machine

/-- A rewrite that carries its own soundness proof. -/
structure Pass where
  run   : {a b : Ty} → Machine a b → Machine a b
  sound : ∀ {a b : Ty} (m : Machine a b), run m ≈ m

namespace Pass

def andThen (p q : Pass) : Pass where
  run   := fun m => q.run (p.run m)
  sound := fun m => TraceEq.trans (q.sound _) (p.sound m)

/-- Wrap an unproved rewrite: keep its result only when `decEquiv` confirms it.
    This is how untrusted or external optimizers join the pipeline. -/
def checked (f : {a b : Ty} → Machine a b → Machine a b) : Pass where
  run   := fun m => if decEquiv (f m) m then f m else m
  sound := fun m => by
    show (if decEquiv (f m) m then f m else m) ≈ m
    split
    · next h => exact (decEquiv_correct _ _).1 h
    · exact TraceEq.refl m

end Pass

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

/-! ## fuseArr: merge adjacent pure parts, bottom-up -/

namespace Machine

def seqFuse {a b c : Ty} : Machine a b → Machine b c → Machine a c
  | .arr f, .arr g => .arr (.comp f g)
  | m, n => m ⟫ n

def parFuse {a b c d : Ty} : Machine a b → Machine c d → Machine (.prod a c) (.prod b d)
  | .arr f, .arr g => .arr (Fn.prodMap f g)
  | m, n => m ∥ n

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

def fuseArr : Pass := ⟨Machine.fuse, Machine.fuse_equiv⟩

end Mealy
