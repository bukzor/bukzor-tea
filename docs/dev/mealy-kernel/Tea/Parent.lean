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

/-- From two states that show and hold the same, and from which every list of
    messages calls the same, `update` at a message causes the same and leaves
    two states of which the same is true. -/
theorem update_agree {a b : Machine M C U V} {s : a.State} {t : b.State}
    (hshown : a.shown s = b.shown t) (hcalls : ∀ ms, a.calls s ms = b.calls t ms)
    (m : M) :
    (a.update s m).2 = (b.update t m).2 ∧
      (a.shown (a.update s m).1 = b.shown (b.update t m).1 ∧
        ∀ ms, a.calls (a.update s m).1 ms = b.calls (b.update t m).1 ms) := by
  obtain ⟨hout, hrest⟩ := obs_step_agree hshown hcalls (some m)
  exact ⟨congrArg Output.caused hout, hrest⟩

/-- From two states that show and hold the same, and from which every list of
    messages calls the same, `updates` down a list causes the same and leaves
    two states of which the same is true. -/
theorem updates_agree {a b : Machine M C U V} {s : a.State} {t : b.State}
    (hshown : a.shown s = b.shown t) (hcalls : ∀ ms, a.calls s ms = b.calls t ms)
    (ms : List M) :
    (a.updates s ms).2 = (b.updates t ms).2 ∧
      (a.shown (a.updates s ms).1 = b.shown (b.updates t ms).1 ∧
        ∀ ns, a.calls (a.updates s ms).1 ns = b.calls (b.updates t ms).1 ns) := by
  induction ms generalizing s t with
  | nil => exact ⟨rfl, hshown, hcalls⟩
  | cons m ms ih =>
    obtain ⟨hc, hs', hcalls'⟩ := update_agree hshown hcalls m
    obtain ⟨hc', hrest⟩ := ih hs' hcalls'
    exact ⟨by simp only [updates, hc, hc'], hrest⟩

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

/-- Parents of two parts' states that show and hold the same show and hold the
    same. -/
theorem parent_shown {a b : Machine PM C U V} {s : a.State} {t : b.State}
    (hshown : a.shown s = b.shown t)
    (holds : List Uo) (handed : Own → List PM) (shows : V → W) :
    (parent a holds handed shows).shown s = (parent b holds handed shows).shown t := by
  have hsubs : a.subscriptions s = b.subscriptions t := congrArg Output.subscriptions hshown
  have hview : a.view s = b.view t := congrArg Output.view hshown
  simp only [Machine.shown, parent, hsubs, hview]

/-- At a message, parents of two parts' states that show and hold the same, and
    from which every list of messages calls the same, cause the same and leave
    two parts' states of which the same is true. -/
theorem parent_update_agree {a b : Machine PM C U V} {s : a.State} {t : b.State}
    (hshown : a.shown s = b.shown t) (hcalls : ∀ ms, a.calls s ms = b.calls t ms)
    (holds : List Uo) (handed : Own → List PM) (shows : V → W) (m : Own ⊕ PM) :
    ((parent a holds handed shows).update s m).2 = ((parent b holds handed shows).update t m).2 ∧
      (a.shown ((parent a holds handed shows).update s m).1 =
          b.shown ((parent b holds handed shows).update t m).1 ∧
        ∀ ms, a.calls ((parent a holds handed shows).update s m).1 ms =
          b.calls ((parent b holds handed shows).update t m).1 ms) := by
  cases m with
  | inl own => exact Machine.updates_agree hshown hcalls (handed own)
  | inr m => exact Machine.update_agree hshown hcalls m

/-- From two parts' states that show and hold the same, and from which every
    list of messages calls the same, every list of messages calls the same of
    their parents. -/
theorem parent_calls {a b : Machine PM C U V} {s : a.State} {t : b.State}
    (hshown : a.shown s = b.shown t) (hcalls : ∀ ms, a.calls s ms = b.calls t ms)
    (holds : List Uo) (handed : Own → List PM) (shows : V → W) (ms : List (Own ⊕ PM)) :
    (parent a holds handed shows).calls s ms = (parent b holds handed shows).calls t ms := by
  induction ms generalizing s t with
  | nil => rfl
  | cons m ms ih =>
    obtain ⟨hc, hs', hcalls'⟩ := parent_update_agree hshown hcalls holds handed shows m
    have hp := parent_shown hs' holds handed shows
    refine List.cons_eq_cons.2 ⟨?_, ih hs' hcalls'⟩
    show Output.mk _ _ _ = Output.mk _ _ _
    have hsubs := congrArg Output.subscriptions hp
    have hview := congrArg Output.view hp
    congr 1

/-- **A parent's congruence.** Parents of rows that no messages tell apart are
    not told apart: a parent reads of its parts only what their four functions
    give. The spec's "Composition": a `Parent` keeps the law by construction. -/
theorem parent_congr {a b : Machine PM C U V} (h : a ≈ b)
    (holds : List Uo) (handed : Own → List PM) (shows : V → W) :
    parent a holds handed shows ≈ parent b holds handed shows := by
  obtain ⟨h0, hc⟩ := (Machine.equiv_iff a b).1 h
  exact (Machine.equiv_iff _ _).2
    ⟨parent_shown h0 holds handed shows, parent_calls h0 hc holds handed shows⟩

end Tea
