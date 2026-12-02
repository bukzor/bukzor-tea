import Mealy.Term

/-! # Derived forms

New features start here and are promoted to a constructor only if they cannot
be derived. -/

namespace Mealy.Machine

/-- The identity machine. -/
def idm {a : Ty} : Machine a a := .arr .id

/-- Unit delay: emit the stored value, store the input. -/
def delay (s : Ty) (init : s.denote) : Machine s s :=
  .loopD s init (.arr Fn.swap)

/-- A Mealy machine: one register around one pure step function. -/
def mealy {i o : Ty} (s : Ty) (init : s.denote)
    (step : Fn (.prod i s) (.prod o s)) : Machine i o :=
  .loopD s init (.arr step)

/-- A Moore machine: the output reads the state only. -/
def moore {i o : Ty} (s : Ty) (init : s.denote)
    (next : Fn (.prod i s) s) (out : Fn s o) : Machine i o :=
  mealy s init (.pair (.comp .snd out) next)

/-- Registered output: a machine followed by a one-step delay. -/
def registered {a b : Ty} (m : Machine a b) (init : b.denote) : Machine a b :=
  m ⟫ delay b init

/-- Feed the input forward alongside the output. -/
def withInput {a b : Ty} (m : Machine a b) : Machine a (.prod a b) :=
  .arr (.pair .id .id) ⟫ (idm ∥ m)

/-- Cascade product (Krohn–Rhodes shape): `n` sees the input and `m`'s output. -/
def cascade {a b c : Ty} (m : Machine a b) (n : Machine (.prod a b) c) : Machine a c :=
  withInput m ⟫ n

end Mealy.Machine
