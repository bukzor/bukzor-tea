import Mealy.Term

namespace Mealy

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

end Machine

end Mealy
