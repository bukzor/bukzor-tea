import Tea.Machine
import Tea.Subscription

/-! ## A parent of a row

`python/tea/derived/parent.py`: `Parent`, a tea machine made of a row of parts
and three things of its author's, written with the row's four functions alone.
Tentative in the Python: the canvas is its one user.

What the Python writes `Own | PartMessage`, a message of the parent's own or a
placed one, is the sum `Own ⊕ PM` here: `.inl` its own, `.inr` its parts'. -/

namespace Tea

namespace Machine
variable {M C U V : Type}

/-- `update` down a list of messages, from a state: the state left, and what
    each caused, joined in order. -/
def updates (P : Machine M C U V) : P.State → List M → P.State × List C
  | s, [] => (s, [])
  | s, m :: ms =>
    ((P.updates (P.update s m).1 ms).1, (P.update s m).2 ++ (P.updates (P.update s m).1 ms).2)

end Machine

/-- `parts`, behind messages of its own. It `holds` subscriptions of its own,
    then what its parts hold. Of each of its own messages its parts are handed
    the messages `handed` gives, in order, and it causes what they cause; a
    message of its parts they are handed as it is. It shows `shows` of its
    parts' views. Its state is theirs. `python/tea/derived/parent.py`,
    `Parent`. -/
def parent {Own PM C Uo U V W : Type} (parts : Machine PM C U V)
    (holds : List Uo) (handed : Own → List PM) (shows : V → W) :
    Machine (Own ⊕ PM) C (Uo ⊕ U) W where
  State := parts.State
  init := parts.init
  update s m := match m with
    | .inl own => parts.updates s (handed own)
    | .inr m => parts.update s m
  view s := shows (parts.view s)
  subscriptions s := holds.map .inl ++ (parts.subscriptions s).map .inr

/-- What a parent holds is a subscription of its own, which gives its own
    messages, or one of its parts', which gives theirs. -/
instance {Uo U E Own PM S : Type} [Subscription Uo E Own S] [Subscription U E PM S] :
    Subscription (Uo ⊕ U) E (Own ⊕ PM) S where
  machine
    | .inl u => (Subscription.machine u).seq (Mealy.Machine.arr (List.map .inl))
    | .inr u => (Subscription.machine u).seq (Mealy.Machine.arr (List.map .inr))
  sources
    | .inl u => Subscription.sources (E := E) (M := Own) u
    | .inr u => Subscription.sources (E := E) (M := PM) u
  samples
    | .inl u => Subscription.samples (E := E) (M := Own) u
    | .inr u => Subscription.samples (E := E) (M := PM) u

variable {Own PM C Uo U V W : Type}

/-- **A parent's congruence.** Parents of rows that no messages tell apart are
    not told apart: a parent reads of its parts only what their four functions
    give. The spec's "Composition": a `Parent` keeps the law by construction. -/
theorem parent_congr {a b : Machine PM C U V} (h : a ≈ b)
    (holds : List Uo) (handed : Own → List PM) (shows : V → W) :
    parent a holds handed shows ≈ parent b holds handed shows := by
  sorry

end Tea
