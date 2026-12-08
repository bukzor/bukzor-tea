import Tea.Changes

/-! ## `changes` and `effects` at the Python's cases

Each case of `DescribeChanges` in `python/tea/changes_test.py`, and the order
`python/tea/pump_test.py` pins in
`it_holds_and_shows_as_a_call_does_before_it_performs_what_it_caused`, written
again over small concrete types and checked by `decide`. The cases beyond those
tests are branches of `changes` that none of them reaches; their expected values
are what `trash/017/cases.py` prints from the Python (`trash/017/output.txt`).
Each case lists the outputs and the effects the Python gives, in order. -/

namespace Tea.ChangesExamples

/-- The sources: `Poke`, `Tick`, `Time`. -/
inductive Src where
  | poke | tick | time
  deriving DecidableEq, Repr

/-- The subscriptions: `Each(source)` and `Sampled(Time, at=at)`. -/
inductive Sub where
  | each (s : Src)
  | sampled (at_ : Src)
  deriving DecidableEq, Repr

/-- The sources the subscriptions name, each once, in order:
    `sources_of` in `python/tea/machine.py`. `Sampled` names its reading
    first, then where it is taken. -/
def sourcesOf (subs : List Sub) : List Src :=
  (subs.flatMap fun
    | .each s => [s]
    | .sampled a => [.time, a]).eraseDups

deriving instance DecidableEq for Effect

/-- `Hold`, `Show` and a cause, as the effects they are. -/
abbrev H (sources : List Src) : Effect Src Bool Nat := .hold sources
abbrev Sh (view : Bool) : Effect Src Bool Nat := .show view
abbrev Ca (c : Nat) : Effect Src Bool Nat := .cause c

/-- The effects of `changes` over a list of outputs, in order, flattened. -/
def changesAt (outs : List (Output Nat Sub Bool)) : List (Effect Src Bool Nat) :=
  ((changes (C := Nat) sourcesOf).run outs).flatten

/-- The effects of `effects` over a list of outputs, in order, flattened. -/
def effectsAt (outs : List (Output Nat Sub Bool)) : List (Effect Src Bool Nat) :=
  ((effects (C := Nat) sourcesOf).run outs).flatten

/-- An output that caused nothing. -/
def out (subs : List Sub) (view : Bool) : Output Nat Sub Bool := ⟨[], subs, view⟩

abbrev P : Sub := .each .poke
abbrev T : Sub := .each .tick

/-- `it_gives_hold_and_show_only_when_what_they_name_changes` -/
example :
    changesAt [out [P] false, out [P, T] true, out [P, T] true, out [P] false] =
      [H [.poke], Sh false, H [.poke, .tick], Sh true, H [.poke], Sh false] := by
  decide

/-- `it_gives_no_hold_when_the_subscriptions_change_but_not_their_sources` -/
example :
    changesAt [out [.sampled .tick, P] false, out [.sampled .tick, P, .sampled .poke] false,
        out [.sampled .tick, P] false] =
      [H [.time, .tick, .poke], Sh false] := by
  decide

/-- The same sources in another order: no hold. -/
example :
    changesAt [out [P, T] false, out [T, P] false] = [H [.poke, .tick], Sh false] := by
  decide

/-- The same view again while the sources change: a hold only. -/
example :
    changesAt [out [P] true, out [P, T] true] = [H [.poke], Sh true, H [.poke, .tick]] := by
  decide

/-- The same sources while the view changes: a show only. -/
example : changesAt [out [P] true, out [P] false] = [H [.poke], Sh true, Sh false] := by
  decide

/-- A source named twice is held once, and is the same set as named once. -/
example : changesAt [out [P, P] true, out [P] true] = [H [.poke], Sh true] := by decide

/-- A source named twice, then the same with another among them. -/
example :
    changesAt [out [P, P] true, out [P, T, P] true] =
      [H [.poke], Sh true, H [.poke, .tick]] := by
  decide

/-- The first output holds and shows, whatever it names. -/
example : changesAt [out [] true, out [] true] = [H [], Sh true] := by decide

/-- A source dropped and then named again is held again. -/
example :
    changesAt [out [P, T] true, out [P] true, out [P, T] true] =
      [H [.poke, .tick], Sh true, H [.poke], H [.poke, .tick]] := by
  decide

/-- `effects` gives the changes, then each cause in order; a later output that
    changes nothing gives its causes alone. -/
example :
    effectsAt [⟨[1, 2], [P], true⟩, ⟨[3], [P], true⟩] =
      [H [.poke], Sh true, Ca 1, Ca 2, Ca 3] := by
  decide

/-- The pump's test: at a poke the program causes two, and, once poked, holds one
    source more; the hold and the show come before the causes. -/
example :
    effectsAt [⟨[], [P], false⟩, ⟨[1, 2], [P, T], true⟩] =
      [H [.poke], Sh false, H [.poke, .tick], Sh true, Ca 1, Ca 2] := by
  decide

end Tea.ChangesExamples
