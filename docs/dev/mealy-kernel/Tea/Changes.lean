import Tea.Machine

/-! ## What a pump performs

`python/tea/changes.py`: `Hold`, `Show`, and the machine that gives them. -/

namespace Tea

variable {C U V S : Type}

/-- What a pump performs: that sources run and no others, that a view be
    shown, or a cause of the program's. `python/tea/changes.py`. -/
inductive Effect (S V C : Type) where
  | hold (sources : List S)
  | show (view : V)
  | cause (c : C)

variable [DecidableEq S] [DecidableEq V]

/-- At each output: `hold` of the sources its subscriptions name, unless they
    are, as a set, those last held; then `show` of its view, unless it is the
    one last shown. At the first, both. `sources` says what an output's
    subscriptions name, each once. `python/tea/changes.py`, `Changes`. -/
def changes (sources : List U → List S) :
    Mealy.Machine (Output C U V) (List (Effect S V C)) :=
  ⟨Option (List S × V), none, fun o last =>
    let held := sources o.subscriptions
    ((match last with
        | some (h, _) => if (h.all held.contains && held.all h.contains) then [] else [.hold held]
        | none => [.hold held]) ++
     (match last with
        | some (_, v) => if v = o.view then [] else [.show o.view]
        | none => [.show o.view]),
     some (held, o.view))⟩

/-- At each output: what `changes` gives there, then what the output caused. -/
def effects (sources : List U → List S) :
    Mealy.Machine (Output C U V) (List (Effect S V C)) :=
  ⟨(changes (C := C) sources).State, (changes (C := C) sources).init, fun o last =>
    (((changes (C := C) sources).step o last).1 ++ o.caused.map .cause,
     ((changes (C := C) sources).step o last).2)⟩


end Tea
