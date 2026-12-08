import Mealy.Each
import Tea.Machine
import Tea.Subscription

/-! ## A row of tea machines

`python/tea/par.py`: `MachineParallel`, a row of parts side by side as one tea
machine; `MachinePair`, the row of two; and `InPlace`, a part's subscription
as its row holds it. A part is told apart by its place, its index in the row.
What the Python writes `Placed(i, x)` is the pair `⟨i, x⟩` here, whose type
says that `x` is of part `i`'s type. -/

namespace Tea

/-- The four types of one part: its messages, causes, subscriptions and
    views. -/
structure Sig where
  M : Type
  C : Type
  U : Type
  V : Type

/-- A part of a row: a tea machine of the types `σ` names. -/
abbrev Part (σ : Sig) := Machine σ.M σ.C σ.U σ.V

/-- A row of states `s`, with `x` at index `i`. -/
def upd {n : Nat} {S : Fin n → Type} (s : ∀ i, S i) (i : Fin n) (x : S i) : ∀ j, S j :=
  fun j => if h : i = j then h ▸ x else s j

/-- A row of `n` parts, side by side, as one tea machine. Its state is each
    part's, at its index. A message at `i` steps part `i` alone, and what that
    causes is at `i`. It shows each part's view at its index, and holds each
    part's subscriptions at that part's index, the parts in order.
    `python/tea/par.py`, `MachineParallel`. -/
def row {n : Nat} (σ : Fin n → Sig) (p : ∀ i, Part (σ i)) :
    Machine (Σ i, (σ i).M) (Σ i, (σ i).C) (Σ i, (σ i).U) (∀ i, (σ i).V) where
  State := ∀ i, (p i).State
  init := fun i => (p i).init
  update s m :=
    (upd s m.1 ((p m.1).update (s m.1) m.2).1,
     ((p m.1).update (s m.1) m.2).2.map (fun c => ⟨m.1, c⟩))
  view s := fun i => (p i).view (s i)
  subscriptions s :=
    (List.finRange n).flatMap fun i => ((p i).subscriptions (s i)).map (fun u => ⟨i, u⟩)

/-- The types of the parts of a row of two. -/
def Sig.two (σ τ : Sig) : Fin 2 → Sig
  | 0 => σ
  | 1 => τ

/-- `first` and `second`, side by side: the row of two.
    `python/tea/par.py`, `MachinePair`. -/
def pair {σ τ : Sig} (first : Part σ) (second : Part τ) :
    Machine (Σ i, (Sig.two σ τ i).M) (Σ i, (Sig.two σ τ i).C) (Σ i, (Sig.two σ τ i).U)
      (∀ i, (Sig.two σ τ i).V) :=
  row (Sig.two σ τ) fun i => match i with
    | 0 => first
    | 1 => second

/-- Each place of a row of two says its part's types (`MachineParallel.__new__`):
    a part's subscriptions are `Subscription`s of its own. Lean cannot see
    through `Sig.two` at an index it does not know, so this says it. -/
instance (σ τ : Sig) (i : Fin 2) {E S : Type} [Subscription σ.U E σ.M S]
    [Subscription τ.U E τ.M S] : Subscription (Sig.two σ τ i).U E (Sig.two σ τ i).M S :=
  match i with
  | 0 => inferInstanceAs (Subscription σ.U E σ.M S)
  | 1 => inferInstanceAs (Subscription τ.U E τ.M S)

/-- A subscription of a row of two is compared as its part's are. -/
instance (σ τ : Sig) (i : Fin 2) [DecidableEq σ.U] [DecidableEq τ.U] :
    DecidableEq (Sig.two σ τ i).U :=
  match i with
  | 0 => inferInstanceAs (DecidableEq σ.U)
  | 1 => inferInstanceAs (DecidableEq τ.U)

/-- A message of a row of two is compared as its part's are. -/
instance (σ τ : Sig) (i : Fin 2) [DecidableEq σ.M] [DecidableEq τ.M] :
    DecidableEq (Sig.two σ τ i).M :=
  match i with
  | 0 => inferInstanceAs (DecidableEq σ.M)
  | 1 => inferInstanceAs (DecidableEq τ.M)

/-- A subscription's machine as a part at index `i` holds it: stepped at each
    event at `i`, as the event placed there, and at each event in no place; at
    an event at another index it gives nothing and keeps its state.
    `python/tea/par.py`, `Placing`, before its messages are placed. -/
def placing {E M : Type} [Places E] (i : Nat) (machine : Mealy.Machine E (List M)) :
    Mealy.Machine E (List M) :=
  (Mealy.Machine.arr (Places.un i)).seq machine.opt

/-- The subscriptions a row holds are its parts', each at its part's index:
    its machine is its own, placed there, and each message it gives is at that
    index. It names the sources its own names, and samples those its own
    samples. `python/tea/core/par.py`, `InPlace`. -/
instance {n : Nat} {E S : Type} {U M : Fin n → Type} [Places E]
    [∀ i, Subscription (U i) E (M i) S] :
    Subscription (Σ i, U i) E (Σ i, M i) S where
  machine u :=
    (placing u.1.val (Subscription.machine u.2)).seq
      (Mealy.Machine.arr (List.map fun m => (⟨u.1, m⟩ : Σ i, M i)))
  sources u := Subscription.sources (E := E) (M := M u.1) u.2
  samples u := Subscription.samples (E := E) (M := M u.1) u.2

end Tea
