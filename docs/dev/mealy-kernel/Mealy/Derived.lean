import Mealy.Term

namespace Mealy

namespace Term

/-! ### Derived forms (the "build up" layer) -/

def delay (s : Ty) (init : s.denote) : Term s s :=
  .loopD s init (.arr Fn.swap)

def mealy {i o : Ty} (s : Ty) (init : s.denote)
    (step : Fn (.prod i s) (.prod o s)) : Term i o :=
  .loopD s init (.arr step)

/-- Moore: the output may look at the state only. -/
def moore {i o : Ty} (s : Ty) (init : s.denote)
    (next : Fn (.prod i s) s) (out : Fn s o) : Term i o :=
  .loopD s init (.arr (.pair (.comp .snd out) next))

/-- Registered output: any machine followed by a one-step delay. -/
def registered {a b : Ty} (m : Term a b) (init : b.denote) : Term a b :=
  m ⟫ delay b init

/-- Feed the input forward alongside the output; the glue for cascades. -/
def withInput {a b : Ty} (m : Term a b) : Term a (.prod a b) :=
  .arr (.pair .id .id) ⟫ (.arr .id ∥ m)

/-- Cascade product (Krohn-Rhodes shape): `n` sees the input and `m`'s output. -/
def cascade {a b c : Ty} (m : Term a b) (n : Term (.prod a b) c) : Term a c :=
  withInput m ⟫ n

-- TODO: setReset flip-flop, mod-n counter, DFA (= `Term i .bit`), product of DFAs.

end Term

end Mealy
