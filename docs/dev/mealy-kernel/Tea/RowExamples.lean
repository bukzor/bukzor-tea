import Tea.RowRun
import Tea.RunExamples

/-! ## The run of a row at the Python's cases

Rows of the programs of `Tea/RunExamples.lean`, as `python/tea/core/par.py`
builds them (`MachinePair`, `MachineParallel`, one inside another), and each
output of `Run` of the row, whole: what the call caused, the subscriptions then
held and the views, each at its place. The values are the Python's, as
`trash/027k/row_transcribe.py` prints them from `tea.core.run.begin` and
`Run.step` over the same row and events, as exported at `7876410`. -/

namespace Tea.RowExamples
open Tea.RunExamples

-- `decide` compares an output of a row: a nest of lists, pairs and options
-- beyond the default size of an instance.
set_option synthInstance.maxSize 1024

/-! ### Events with places -/

/-- An event that may be placed: `Placed(i, e)` in the Python (`machine.py`),
    nested to any depth. -/
inductive PEv where
  /-- An event in no place: any event of `python/tea/fixtures.py`. -/
  | ev (e : Ev)
  /-- `Placed(i, e)`: `e` in the place of the part at index `i`. -/
  | placed (i : Nat) (e : PEv)
  deriving DecidableEq, Repr

/-- `Placing.step`: a part at index `i` is given an event in no place as
    itself, an event at `i` as what it places, and one at another index not at
    all. -/
instance : Places PEv where
  un i
    | .ev e => some (.ev e)
    | .placed j e => if i = j then some e else none

/-- The subscriptions of a leaf part, of the events that may be placed: the
    classes of `Ev`. A placed event is of none of them, as in the Python an
    `Each` or a `Sampled` does nothing at a `Placed` (`isinstance`); an event
    in a place reaches them only through a row's `InPlace`. -/
def PSub := Subscr

instance : DecidableEq PSub := inferInstanceAs (DecidableEq Subscr)

instance : Subscription PSub PEv Msg Cls where
  machine u :=
    (Mealy.Machine.arr fun (e : PEv) => match e with
      | .ev e => some e
      | .placed _ _ => none).seq (Subscription.machine (U := Subscr) (E := Ev) u).opt
  sources u := Subscription.sources (U := Subscr) (E := Ev) u

/-! ### The parts, and the rows -/

/-- The types of a leaf part of a row: messages, `Double` causes, `PSub`
    subscriptions and views `V`. -/
abbrev SigL (V : Type) : Sig := ⟨Msg, Double, PSub, V⟩

/-- A program that causes nothing, as a part of a row whose causes are
    `Double`: the programs of `RunExamples` that the Python writes with no
    cause (`Witness`, `Twice`, `TimesPokesOnceTicked`) never cause one. -/
def quiet {V : Type} (P : Machine Msg Unit Subscr V) : Part (SigL V) where
  State := P.State
  init := P.init
  update s m := ((P.update s m).1, [])
  view := P.view
  subscriptions := P.subscriptions

/-- `Witness()`. -/
def witnessP : Part (SigL (List Msg)) := quiet witness

/-- `Twice()`. -/
def twiceP : Part (SigL (List Msg)) := quiet twice

/-- `TimesPokesOnceTicked()`. -/
def pokedP : Part (SigL (List Msg)) := quiet timesPokesOnceTicked

/-- `FirstDoubled(ns=ns)`. -/
def doublerP (ns : List Nat) : Part (SigL (Option Nat)) := firstDoubled ns

/-- The types of a `MachinePair` of parts of types `σ` and `τ`, as a part of a
    larger row. -/
abbrev Sig.pair (σ τ : Sig) : Sig :=
  ⟨Σ i, (Sig.two σ τ i).M, Σ i, (Sig.two σ τ i).C, Σ i, (Sig.two σ τ i).U,
   ∀ i, (Sig.two σ τ i).V⟩

/-- `MachinePair(first, second)`, as a part of a larger row. -/
def pairP {σ τ : Sig} (first : Part σ) (second : Part τ) : Part (Sig.pair σ τ) :=
  pair first second

/-- Each place of a row of two says its part's types (`MachineParallel.__new__`);
    a part's subscriptions are `Subscription`s of its own. -/
instance (σ τ : Sig) (i : Fin 2) {E S : Type} [Subscription σ.U E σ.M S]
    [Subscription τ.U E τ.M S] : Subscription (Sig.two σ τ i).U E (Sig.two σ τ i).M S :=
  match i with
  | 0 => inferInstanceAs (Subscription σ.U E σ.M S)
  | 1 => inferInstanceAs (Subscription τ.U E τ.M S)

instance (σ τ : Sig) (i : Fin 2) [DecidableEq σ.U] [DecidableEq τ.U] :
    DecidableEq (Sig.two σ τ i).U :=
  match i with
  | 0 => inferInstanceAs (DecidableEq σ.U)
  | 1 => inferInstanceAs (DecidableEq τ.U)

instance (σ τ : Sig) (i : Fin 2) [DecidableEq σ.M] [DecidableEq τ.M] :
    DecidableEq (Sig.two σ τ i).M :=
  match i with
  | 0 => inferInstanceAs (DecidableEq σ.M)
  | 1 => inferInstanceAs (DecidableEq τ.M)

/-- The views of a row of three: of the types of `witnessP`, `doublerP` and
    `pokedP`. -/
abbrev View3 : Fin 3 → Type
  | 0 => List Msg
  | 1 => Option Nat
  | 2 => List Msg

/-- The types of the parts of a row of three. -/
abbrev sig3 : Fin 3 → Sig := fun i => ⟨Msg, Double, PSub, View3 i⟩

/-- `MachineParallel(Witness(), FirstDoubled(ns=(1,)), TimesPokesOnceTicked())`. -/
def witnessDoublerPoked : Machine (Σ i, (sig3 i).M) (Σ i, (sig3 i).C) (Σ i, (sig3 i).U)
    (∀ i, (sig3 i).V) :=
  row sig3 fun i => match i with
    | 0 => witnessP
    | 1 => doublerP [1]
    | 2 => pokedP

/-- `MachinePair(FirstDoubled(ns=(1, 2)), TimesPokesOnceTicked())`. -/
def doublerPoked := pair (doublerP [1, 2]) pokedP

/-- `MachinePair(TimesPokesOnceTicked(), FirstDoubled(ns=(1,)))`. -/
def pokedDoubler := pair pokedP (doublerP [1])

/-- `MachinePair(Twice(), Twice())`. -/
def twiceTwice := pair twiceP twiceP

/-- `MachinePair(Witness(), MachinePair(FirstDoubled(ns=(1,)),
    TimesPokesOnceTicked()))`. -/
def witnessThenDoublerPoked := pair witnessP (pairP (doublerP [1]) pokedP)

/-- `MachinePair(MachinePair(Witness(), FirstDoubled(ns=(1,))),
    TimesPokesOnceTicked())`. -/
def witnessDoublerThenPoked := pair (pairP witnessP (doublerP [1])) pokedP

/-! ### What a run of a row gives, whole -/

/-- A place, as the indexes of the parts it passes through: `[]` for none, `[1,
    0]` for `Placed(1, Placed(0, _))`. -/
abbrev Path := List Nat

/-- What an output of a row is read as: each cause and each subscription with
    its place, and the views. -/
abbrev Seen (W : Type) := List (Path × Double) × List (Path × Subscr) × W

/-- An output read by how to read a cause, a subscription and the views. -/
def whole {C U V W : Type} (fc : C → Path × Double) (fu : U → Path × Subscr)
    (fv : V → W) (o : Output C U V) : Seen W :=
  (o.caused.map fc, o.subscriptions.map fu, fv o.view)

/-- A cause of a leaf part, in no place. -/
def leafC (c : Double) : Path × Double := ([], c)

/-- A subscription of a leaf part, in no place. -/
def leafU (u : PSub) : Path × Subscr := ([], u)

/-- A cause of a row of two, with its place, by how its parts' are read. -/
def atC {σ τ : Sig} (f : σ.C → Path × Double) (g : τ.C → Path × Double) :
    (Σ i, (Sig.two σ τ i).C) → Path × Double
  | ⟨0, x⟩ => (0 :: (f x).1, (f x).2)
  | ⟨1, x⟩ => (1 :: (g x).1, (g x).2)

/-- A subscription of a row of two, with its place, by how its parts' are read. -/
def atU {σ τ : Sig} (f : σ.U → Path × Subscr) (g : τ.U → Path × Subscr) :
    (Σ i, (Sig.two σ τ i).U) → Path × Subscr
  | ⟨0, x⟩ => (0 :: (f x).1, (f x).2)
  | ⟨1, x⟩ => (1 :: (g x).1, (g x).2)

/-- An output of a row of two leaves, read: the views are a pair. -/
def see2 {a b : Type} :
    RowOutput (Sig.two (SigL a) (SigL b)) → Seen (a × b) :=
  whole (atC leafC leafC) (atU leafU leafU) fun v => (v 0, v 1)

/-- An output of a row of three leaves of `View3`, read: the views are a
    triple. -/
def see3 : RowOutput sig3 → Seen (List Msg × Option Nat × List Msg) :=
  whole (fun c => ([c.1.val], c.2)) (fun u => ([u.1.val], u.2)) fun v => (v 0, v 1, v 2)

/-- An output of a leaf then a row of two leaves, read: the views are a
    triple, the second two the inner row's. -/
def seeRight {a b c : Type} :
    RowOutput (Sig.two (SigL a) (Sig.pair (SigL b) (SigL c))) → Seen (a × b × c) :=
  whole (atC leafC (atC (σ := SigL b) (τ := SigL c) leafC leafC))
    (atU leafU (atU (σ := SigL b) (τ := SigL c) leafU leafU))
    fun v => (v 0, v 1 0, v 1 1)

/-- An output of a row of two leaves then a leaf, read: the views are a
    triple, the first two the inner row's. -/
def seeLeft {a b c : Type} :
    RowOutput (Sig.two (Sig.pair (SigL a) (SigL b)) (SigL c)) → Seen (a × b × c) :=
  whole (atC (σ := Sig.pair (SigL a) (SigL b)) (atC (σ := SigL a) (τ := SigL b) leafC leafC) leafC)
    (atU (σ := Sig.pair (SigL a) (SigL b)) (atU (σ := SigL a) (τ := SigL b) leafU leafU) leafU)
    fun v => (v 0 0, v 0 1, v 1)

/-- What the run of a row gives at each event, each output read: one list of
    outputs per event. -/
def rowRuns {M C U V W : Type} [DecidableEq U] [DecidableEq M]
    [Subscription U PEv M Cls] (see : Output C U V → W) (P : Machine M C U V)
    (events : List PEv) : List (List W) :=
  ((Run (E := PEv) (S := Cls) P).run events).map (·.map see)

/-! ### Each case

A row, its events, and what its run gives at each: first what `begin` gives,
then the outputs at each event, one list per event. A `Subs` is a list of
subscriptions, each with its place, that appears more than once in a case. -/

-- doublerPokedNoPlace
def doublerPokedNoPlaceEvents : List PEv :=
  [.ev (.time 100), .ev (.tick 1), .ev .poke, .ev .started,
   .ev (.doubled 1 2), .ev .poke, .ev .poke]
def doublerPokedNoPlaceSubsA : List (Path × Subscr) :=
  [([0], .each .started), ([1], .sampled .time .tick), ([1], .each .poke),
   ([1], .sampled .time .poke)]
def doublerPokedNoPlaceSubsB : List (Path × Subscr) :=
  [([0], .each .doubled), ([1], .sampled .time .tick), ([1], .each .poke),
   ([1], .sampled .time .poke)]
def doublerPokedNoPlaceSubsC : List (Path × Subscr) :=
  [([1], .sampled .time .tick), ([1], .each .poke),
   ([1], .sampled .time .poke)]
def doublerPokedNoPlaceSubsD : List (Path × Subscr) :=
  [([1], .sampled .time .tick), ([1], .each .poke)]
def doublerPokedNoPlaceSubsE : List (Path × Subscr) :=
  [([0], .each .started), ([1], .sampled .time .tick), ([1], .each .poke)]

example : see2 (doublerPoked.first) =
    ([], doublerPokedNoPlaceSubsE, (none, [])) := by decide

example : rowRuns see2 doublerPoked doublerPokedNoPlaceEvents =
    [[],
    [([], doublerPokedNoPlaceSubsA, (none, [at_ 100 (.tick 1)]))],
    [([], doublerPokedNoPlaceSubsA, (none, [at_ 100 (.tick 1), poke]))],
    [([([0], ⟨1⟩), ([0], ⟨2⟩)], doublerPokedNoPlaceSubsB, (none, [at_ 100 (.tick 1), poke]))],
    [([], doublerPokedNoPlaceSubsC, (some 2, [at_ 100 (.tick 1), poke]))],
    [([], doublerPokedNoPlaceSubsD, (some 2, [at_ 100 (.tick 1), poke, poke]))],
    [([], doublerPokedNoPlaceSubsD, (some 2, [at_ 100 (.tick 1), poke, poke, poke]))]] := by decide

-- doublerPokedAtEachIndex
def doublerPokedAtEachIndexEvents : List PEv :=
  [.placed 0 (.ev .started), .placed 1 (.ev (.time 100)),
   .placed 1 (.ev (.tick 1)), .placed 0 (.ev (.doubled 1 2)),
   .placed 1 (.ev .poke), .placed 1 (.ev .poke)]
def doublerPokedAtEachIndexSubsA : List (Path × Subscr) :=
  [([0], .each .doubled), ([1], .sampled .time .tick), ([1], .each .poke)]
def doublerPokedAtEachIndexSubsB : List (Path × Subscr) :=
  [([0], .each .doubled), ([1], .sampled .time .tick), ([1], .each .poke),
   ([1], .sampled .time .poke)]
def doublerPokedAtEachIndexSubsC : List (Path × Subscr) :=
  [([1], .sampled .time .tick), ([1], .each .poke),
   ([1], .sampled .time .poke)]
def doublerPokedAtEachIndexSubsD : List (Path × Subscr) :=
  [([1], .sampled .time .tick), ([1], .each .poke)]
def doublerPokedAtEachIndexSubsE : List (Path × Subscr) :=
  [([0], .each .started), ([1], .sampled .time .tick), ([1], .each .poke)]

example : see2 (doublerPoked.first) =
    ([], doublerPokedAtEachIndexSubsE, (none, [])) := by decide

example : rowRuns see2 doublerPoked doublerPokedAtEachIndexEvents =
    [[([([0], ⟨1⟩), ([0], ⟨2⟩)], doublerPokedAtEachIndexSubsA, (none, []))],
    [],
    [([], doublerPokedAtEachIndexSubsB, (none, [at_ 100 (.tick 1)]))],
    [([], doublerPokedAtEachIndexSubsC, (some 2, [at_ 100 (.tick 1)]))],
    [([], doublerPokedAtEachIndexSubsC, (some 2, [at_ 100 (.tick 1), poke]))],
    [([], doublerPokedAtEachIndexSubsD, (some 2, [at_ 100 (.tick 1), poke, poke]))]] := by decide

-- doublerPokedPastTheEnd
def doublerPokedPastTheEndEvents : List PEv :=
  [.placed 2 (.ev .started), .placed 5 (.ev .poke), .placed 0 (.ev .started),
   .placed 7 (.ev (.doubled 1 2)), .placed 1 (.ev (.time 3))]
def doublerPokedPastTheEndSubsA : List (Path × Subscr) :=
  [([0], .each .doubled), ([1], .sampled .time .tick), ([1], .each .poke)]
def doublerPokedPastTheEndSubsB : List (Path × Subscr) :=
  [([0], .each .started), ([1], .sampled .time .tick), ([1], .each .poke)]

example : see2 (doublerPoked.first) =
    ([], doublerPokedPastTheEndSubsB, (none, [])) := by decide

example : rowRuns see2 doublerPoked doublerPokedPastTheEndEvents =
    [[],
    [],
    [([([0], ⟨1⟩), ([0], ⟨2⟩)], doublerPokedPastTheEndSubsA, (none, []))],
    [],
    []] := by decide

-- twiceTwiceTheSameEvent
def twiceTwiceTheSameEventEvents : List PEv :=
  [.ev (.time 1), .ev (.tick 1), .ev .poke, .placed 1 (.ev (.time 2)),
   .ev (.tock 2), .ev .poke, .placed 0 (.ev (.tick 3)), .placed 1 (.ev .poke)]
def twiceTwiceTheSameEventSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([0], .sampled .time .tick), ([0], .each .poke),
   ([0], .sampled .time .tock), ([1], .sampled .time .tick),
   ([1], .each .poke), ([1], .sampled .time .tick), ([1], .each .poke),
   ([1], .sampled .time .tock)]

example : see2 (twiceTwice.first) =
    ([], twiceTwiceTheSameEventSubsA, ([], [])) := by decide

example : rowRuns see2 twiceTwice twiceTwiceTheSameEventEvents =
    [[],
    [([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1)], [])),
     ([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1)], [at_ 1 (.tick 1)]))],
    [([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke], [at_ 1 (.tick 1)])),
     ([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke], [at_ 1 (.tick 1), poke]))],
    [],
    [([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke, at_ 1 (.tock 2)], [at_ 1 (.tick 1), poke])),
     ([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke, at_ 1 (.tock 2)],
           [at_ 1 (.tick 1), poke, at_ 2 (.tock 2)]))],
    [([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke, at_ 1 (.tock 2), poke],
           [at_ 1 (.tick 1), poke, at_ 2 (.tock 2)])),
     ([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke, at_ 1 (.tock 2), poke],
           [at_ 1 (.tick 1), poke, at_ 2 (.tock 2), poke]))],
    [([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke, at_ 1 (.tock 2), poke, at_ 1 (.tick 3)],
           [at_ 1 (.tick 1), poke, at_ 2 (.tock 2), poke]))],
    [([], twiceTwiceTheSameEventSubsA, ([at_ 1 (.tick 1), poke, at_ 1 (.tock 2), poke, at_ 1 (.tick 3)],
           [at_ 1 (.tick 1), poke, at_ 2 (.tock 2), poke, poke]))]] := by decide

-- pokedDoublerChanges
def pokedDoublerChangesEvents : List PEv :=
  [.ev .started, .ev (.time 100), .ev (.tick 1), .ev (.time 200), .ev .poke,
   .ev (.doubled 1 2), .ev .poke]
def pokedDoublerChangesSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled)]
def pokedDoublerChangesSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([0], .sampled .time .poke), ([1], .each .doubled)]
def pokedDoublerChangesSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([0], .sampled .time .poke)]
def pokedDoublerChangesSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke)]
def pokedDoublerChangesSubsE : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .started)]

example : see2 (pokedDoubler.first) =
    ([], pokedDoublerChangesSubsE, ([], none)) := by decide

example : rowRuns see2 pokedDoubler pokedDoublerChangesEvents =
    [[([([1], ⟨1⟩)], pokedDoublerChangesSubsA, ([], none))],
    [],
    [([], pokedDoublerChangesSubsB, ([at_ 100 (.tick 1)], none))],
    [],
    [([], pokedDoublerChangesSubsB, ([at_ 100 (.tick 1), poke], none)),
     ([], pokedDoublerChangesSubsB, ([at_ 100 (.tick 1), poke, at_ 200 .poke], none))],
    [([], pokedDoublerChangesSubsC, ([at_ 100 (.tick 1), poke, at_ 200 .poke], some 2))],
    [([], pokedDoublerChangesSubsD, ([at_ 100 (.tick 1), poke, at_ 200 .poke, poke], some 2))]] := by decide

-- pokedDoublerAtEachIndex
def pokedDoublerAtEachIndexEvents : List PEv :=
  [.placed 1 (.ev .started), .placed 0 (.ev (.time 100)),
   .placed 0 (.ev (.tick 1)), .placed 0 (.ev (.time 200)),
   .placed 0 (.ev .poke), .placed 1 (.ev (.doubled 1 2)),
   .placed 0 (.ev .poke), .placed 1 (.ev .poke)]
def pokedDoublerAtEachIndexSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled)]
def pokedDoublerAtEachIndexSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([0], .sampled .time .poke), ([1], .each .doubled)]
def pokedDoublerAtEachIndexSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([0], .sampled .time .poke)]
def pokedDoublerAtEachIndexSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke)]
def pokedDoublerAtEachIndexSubsE : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .started)]

example : see2 (pokedDoubler.first) =
    ([], pokedDoublerAtEachIndexSubsE, ([], none)) := by decide

example : rowRuns see2 pokedDoubler pokedDoublerAtEachIndexEvents =
    [[([([1], ⟨1⟩)], pokedDoublerAtEachIndexSubsA, ([], none))],
    [],
    [([], pokedDoublerAtEachIndexSubsB, ([at_ 100 (.tick 1)], none))],
    [],
    [([], pokedDoublerAtEachIndexSubsB, ([at_ 100 (.tick 1), poke], none)),
     ([], pokedDoublerAtEachIndexSubsB, ([at_ 100 (.tick 1), poke, at_ 200 .poke], none))],
    [([], pokedDoublerAtEachIndexSubsC, ([at_ 100 (.tick 1), poke, at_ 200 .poke], some 2))],
    [([], pokedDoublerAtEachIndexSubsD, ([at_ 100 (.tick 1), poke, at_ 200 .poke, poke], some 2))],
    []] := by decide

-- witnessDoublerPokedNoPlace
def witnessDoublerPokedNoPlaceEvents : List PEv :=
  [.ev (.time 0), .ev .started, .ev (.tick 1), .ev .poke, .ev (.doubled 1 2),
   .ev (.tick 2), .ev .poke]
def witnessDoublerPokedNoPlaceSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled),
   ([2], .sampled .time .tick), ([2], .each .poke)]
def witnessDoublerPokedNoPlaceSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled),
   ([2], .sampled .time .tick), ([2], .each .poke),
   ([2], .sampled .time .poke)]
def witnessDoublerPokedNoPlaceSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([2], .sampled .time .tick), ([2], .each .poke),
   ([2], .sampled .time .poke)]
def witnessDoublerPokedNoPlaceSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([2], .sampled .time .tick), ([2], .each .poke)]
def witnessDoublerPokedNoPlaceSubsE : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .started),
   ([2], .sampled .time .tick), ([2], .each .poke)]

example : see3 (witnessDoublerPoked.first) =
    ([], witnessDoublerPokedNoPlaceSubsE, ([], none, [])) := by decide

example : rowRuns see3 witnessDoublerPoked witnessDoublerPokedNoPlaceEvents =
    [[],
    [([([1], ⟨1⟩)], witnessDoublerPokedNoPlaceSubsA, ([], none, []))],
    [([], witnessDoublerPokedNoPlaceSubsA, ([at_ 0 (.tick 1)], none, [])),
     ([], witnessDoublerPokedNoPlaceSubsB, ([at_ 0 (.tick 1)], none, [at_ 0 (.tick 1)]))],
    [([], witnessDoublerPokedNoPlaceSubsB, ([at_ 0 (.tick 1), poke], none, [at_ 0 (.tick 1)])),
     ([], witnessDoublerPokedNoPlaceSubsB, ([at_ 0 (.tick 1), poke], none, [at_ 0 (.tick 1), poke]))],
    [([], witnessDoublerPokedNoPlaceSubsC, ([at_ 0 (.tick 1), poke], some 2, [at_ 0 (.tick 1), poke]))],
    [([], witnessDoublerPokedNoPlaceSubsC, ([at_ 0 (.tick 1), poke, at_ 0 (.tick 2)], some 2,
           [at_ 0 (.tick 1), poke])),
     ([], witnessDoublerPokedNoPlaceSubsC, ([at_ 0 (.tick 1), poke, at_ 0 (.tick 2)], some 2,
           [at_ 0 (.tick 1), poke, at_ 0 (.tick 2)]))],
    [([], witnessDoublerPokedNoPlaceSubsC, ([at_ 0 (.tick 1), poke, at_ 0 (.tick 2), poke], some 2,
           [at_ 0 (.tick 1), poke, at_ 0 (.tick 2)])),
     ([], witnessDoublerPokedNoPlaceSubsD, ([at_ 0 (.tick 1), poke, at_ 0 (.tick 2), poke], some 2,
           [at_ 0 (.tick 1), poke, at_ 0 (.tick 2), poke]))]] := by decide

-- witnessDoublerPokedAtEachIndex
def witnessDoublerPokedAtEachIndexEvents : List PEv :=
  [.placed 0 (.ev (.time 1)), .placed 0 (.ev (.tick 1)),
   .placed 1 (.ev .started), .placed 2 (.ev (.time 2)),
   .placed 2 (.ev (.tick 2)), .placed 1 (.ev (.doubled 1 2)),
   .placed 2 (.ev .poke), .placed 0 (.ev .poke), .placed 2 (.ev .poke)]
def witnessDoublerPokedAtEachIndexSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .started),
   ([2], .sampled .time .tick), ([2], .each .poke)]
def witnessDoublerPokedAtEachIndexSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled),
   ([2], .sampled .time .tick), ([2], .each .poke)]
def witnessDoublerPokedAtEachIndexSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled),
   ([2], .sampled .time .tick), ([2], .each .poke),
   ([2], .sampled .time .poke)]
def witnessDoublerPokedAtEachIndexSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([2], .sampled .time .tick), ([2], .each .poke),
   ([2], .sampled .time .poke)]
def witnessDoublerPokedAtEachIndexSubsE : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([2], .sampled .time .tick), ([2], .each .poke)]

example : see3 (witnessDoublerPoked.first) =
    ([], witnessDoublerPokedAtEachIndexSubsA, ([], none, [])) := by decide

example : rowRuns see3 witnessDoublerPoked witnessDoublerPokedAtEachIndexEvents =
    [[],
    [([], witnessDoublerPokedAtEachIndexSubsA, ([at_ 1 (.tick 1)], none, []))],
    [([([1], ⟨1⟩)], witnessDoublerPokedAtEachIndexSubsB, ([at_ 1 (.tick 1)], none, []))],
    [],
    [([], witnessDoublerPokedAtEachIndexSubsC, ([at_ 1 (.tick 1)], none, [at_ 2 (.tick 2)]))],
    [([], witnessDoublerPokedAtEachIndexSubsD, ([at_ 1 (.tick 1)], some 2, [at_ 2 (.tick 2)]))],
    [([], witnessDoublerPokedAtEachIndexSubsD, ([at_ 1 (.tick 1)], some 2, [at_ 2 (.tick 2), poke]))],
    [([], witnessDoublerPokedAtEachIndexSubsD, ([at_ 1 (.tick 1), poke], some 2, [at_ 2 (.tick 2), poke]))],
    [([], witnessDoublerPokedAtEachIndexSubsE, ([at_ 1 (.tick 1), poke], some 2, [at_ 2 (.tick 2), poke, poke]))]] := by decide

-- witnessDoublerPokedMixed
def witnessDoublerPokedMixedEvents : List PEv :=
  [.ev (.time 0), .ev .started, .placed 2 (.ev (.tick 1)),
   .placed 0 (.ev .poke), .ev (.doubled 1 2), .ev (.tick 2),
   .placed 1 (.ev .poke), .ev .poke, .placed 3 (.ev .poke)]
def witnessDoublerPokedMixedSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled),
   ([2], .sampled .time .tick), ([2], .each .poke)]
def witnessDoublerPokedMixedSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .doubled),
   ([2], .sampled .time .tick), ([2], .each .poke),
   ([2], .sampled .time .poke)]
def witnessDoublerPokedMixedSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([2], .sampled .time .tick), ([2], .each .poke),
   ([2], .sampled .time .poke)]
def witnessDoublerPokedMixedSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1], .each .started),
   ([2], .sampled .time .tick), ([2], .each .poke)]

example : see3 (witnessDoublerPoked.first) =
    ([], witnessDoublerPokedMixedSubsD, ([], none, [])) := by decide

example : rowRuns see3 witnessDoublerPoked witnessDoublerPokedMixedEvents =
    [[],
    [([([1], ⟨1⟩)], witnessDoublerPokedMixedSubsA, ([], none, []))],
    [([], witnessDoublerPokedMixedSubsB, ([], none, [at_ 0 (.tick 1)]))],
    [([], witnessDoublerPokedMixedSubsB, ([poke], none, [at_ 0 (.tick 1)]))],
    [([], witnessDoublerPokedMixedSubsC, ([poke], some 2, [at_ 0 (.tick 1)]))],
    [([], witnessDoublerPokedMixedSubsC, ([poke, at_ 0 (.tick 2)], some 2, [at_ 0 (.tick 1)])),
     ([], witnessDoublerPokedMixedSubsC, ([poke, at_ 0 (.tick 2)], some 2, [at_ 0 (.tick 1), at_ 0 (.tick 2)]))],
    [],
    [([], witnessDoublerPokedMixedSubsC, ([poke, at_ 0 (.tick 2), poke], some 2,
           [at_ 0 (.tick 1), at_ 0 (.tick 2)])),
     ([], witnessDoublerPokedMixedSubsC, ([poke, at_ 0 (.tick 2), poke], some 2,
           [at_ 0 (.tick 1), at_ 0 (.tick 2), poke]))],
    []] := by decide

-- witnessThenDoublerPokedNested
def witnessThenDoublerPokedNestedEvents : List PEv :=
  [.placed 1 (.placed 0 (.ev .started)),
   .placed 1 (.placed 1 (.ev (.time 100))),
   .placed 1 (.placed 1 (.ev (.tick 1))),
   .placed 1 (.placed 0 (.ev (.doubled 1 2))), .placed 0 (.ev .poke),
   .placed 1 (.placed 1 (.ev .poke)), .placed 1 (.placed 1 (.ev .poke)),
   .placed 1 (.placed 5 (.ev .poke)), .placed 0 (.placed 0 (.ev .poke))]
def witnessThenDoublerPokedNestedSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .doubled),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]
def witnessThenDoublerPokedNestedSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .doubled),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke),
   ([1, 1], .sampled .time .poke)]
def witnessThenDoublerPokedNestedSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke),
   ([1, 1], .sampled .time .poke)]
def witnessThenDoublerPokedNestedSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]
def witnessThenDoublerPokedNestedSubsE : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .started),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]

example : seeRight (witnessThenDoublerPoked.first) =
    ([], witnessThenDoublerPokedNestedSubsE, ([], none, [])) := by decide

example : rowRuns seeRight witnessThenDoublerPoked witnessThenDoublerPokedNestedEvents =
    [[([([1, 0], ⟨1⟩)], witnessThenDoublerPokedNestedSubsA, ([], none, []))],
    [],
    [([], witnessThenDoublerPokedNestedSubsB, ([], none, [at_ 100 (.tick 1)]))],
    [([], witnessThenDoublerPokedNestedSubsC, ([], some 2, [at_ 100 (.tick 1)]))],
    [([], witnessThenDoublerPokedNestedSubsC, ([poke], some 2, [at_ 100 (.tick 1)]))],
    [([], witnessThenDoublerPokedNestedSubsC, ([poke], some 2, [at_ 100 (.tick 1), poke]))],
    [([], witnessThenDoublerPokedNestedSubsD, ([poke], some 2, [at_ 100 (.tick 1), poke, poke]))],
    [],
    []] := by decide

-- witnessThenDoublerPokedNoPlace
def witnessThenDoublerPokedNoPlaceEvents : List PEv :=
  [.ev (.time 0), .ev .started, .ev (.tick 1), .ev .poke, .ev (.doubled 1 2),
   .ev .poke, .ev .poke]
def witnessThenDoublerPokedNoPlaceSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .doubled),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]
def witnessThenDoublerPokedNoPlaceSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .doubled),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke),
   ([1, 1], .sampled .time .poke)]
def witnessThenDoublerPokedNoPlaceSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke),
   ([1, 1], .sampled .time .poke)]
def witnessThenDoublerPokedNoPlaceSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]
def witnessThenDoublerPokedNoPlaceSubsE : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .started),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]

example : seeRight (witnessThenDoublerPoked.first) =
    ([], witnessThenDoublerPokedNoPlaceSubsE, ([], none, [])) := by decide

example : rowRuns seeRight witnessThenDoublerPoked witnessThenDoublerPokedNoPlaceEvents =
    [[],
    [([([1, 0], ⟨1⟩)], witnessThenDoublerPokedNoPlaceSubsA, ([], none, []))],
    [([], witnessThenDoublerPokedNoPlaceSubsA, ([at_ 0 (.tick 1)], none, [])),
     ([], witnessThenDoublerPokedNoPlaceSubsB, ([at_ 0 (.tick 1)], none, [at_ 0 (.tick 1)]))],
    [([], witnessThenDoublerPokedNoPlaceSubsB, ([at_ 0 (.tick 1), poke], none, [at_ 0 (.tick 1)])),
     ([], witnessThenDoublerPokedNoPlaceSubsB, ([at_ 0 (.tick 1), poke], none, [at_ 0 (.tick 1), poke]))],
    [([], witnessThenDoublerPokedNoPlaceSubsC, ([at_ 0 (.tick 1), poke], some 2, [at_ 0 (.tick 1), poke]))],
    [([], witnessThenDoublerPokedNoPlaceSubsC, ([at_ 0 (.tick 1), poke, poke], some 2, [at_ 0 (.tick 1), poke])),
     ([], witnessThenDoublerPokedNoPlaceSubsD, ([at_ 0 (.tick 1), poke, poke], some 2,
           [at_ 0 (.tick 1), poke, poke]))],
    [([], witnessThenDoublerPokedNoPlaceSubsD, ([at_ 0 (.tick 1), poke, poke, poke], some 2,
           [at_ 0 (.tick 1), poke, poke])),
     ([], witnessThenDoublerPokedNoPlaceSubsD, ([at_ 0 (.tick 1), poke, poke, poke], some 2,
           [at_ 0 (.tick 1), poke, poke, poke]))]] := by decide

-- witnessThenDoublerPokedMixed
def witnessThenDoublerPokedMixedEvents : List PEv :=
  [.placed 1 (.ev .started), .placed 1 (.placed 0 (.ev .started)),
   .ev (.time 5), .placed 1 (.ev (.tick 1)),
   .placed 1 (.placed 1 (.ev .poke)), .ev .poke, .placed 0 (.ev (.time 7)),
   .placed 0 (.ev (.tick 2)), .placed 1 (.placed 0 (.ev (.doubled 1 2)))]
def witnessThenDoublerPokedMixedSubsA : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .doubled),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]
def witnessThenDoublerPokedMixedSubsB : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .doubled),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke),
   ([1, 1], .sampled .time .poke)]
def witnessThenDoublerPokedMixedSubsC : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]
def witnessThenDoublerPokedMixedSubsD : List (Path × Subscr) :=
  [([0], .sampled .time .tick), ([0], .each .poke), ([1, 0], .each .started),
   ([1, 1], .sampled .time .tick), ([1, 1], .each .poke)]

example : seeRight (witnessThenDoublerPoked.first) =
    ([], witnessThenDoublerPokedMixedSubsD, ([], none, [])) := by decide

example : rowRuns seeRight witnessThenDoublerPoked witnessThenDoublerPokedMixedEvents =
    [[([([1, 0], ⟨1⟩)], witnessThenDoublerPokedMixedSubsA, ([], none, []))],
    [],
    [],
    [([], witnessThenDoublerPokedMixedSubsB, ([], none, [at_ 5 (.tick 1)]))],
    [([], witnessThenDoublerPokedMixedSubsB, ([], none, [at_ 5 (.tick 1), poke]))],
    [([], witnessThenDoublerPokedMixedSubsB, ([poke], none, [at_ 5 (.tick 1), poke])),
     ([], witnessThenDoublerPokedMixedSubsA, ([poke], none, [at_ 5 (.tick 1), poke, poke]))],
    [],
    [([], witnessThenDoublerPokedMixedSubsA, ([poke, at_ 7 (.tick 2)], none, [at_ 5 (.tick 1), poke, poke]))],
    [([], witnessThenDoublerPokedMixedSubsC, ([poke, at_ 7 (.tick 2)], some 2, [at_ 5 (.tick 1), poke, poke]))]] := by decide

-- witnessDoublerThenPokedNested
def witnessDoublerThenPokedNestedEvents : List PEv :=
  [.placed 0 (.placed 1 (.ev .started)),
   .placed 0 (.placed 1 (.ev (.doubled 1 2))), .placed 1 (.ev (.time 5)),
   .placed 1 (.ev (.tick 1)), .placed 0 (.placed 0 (.ev (.time 1))),
   .placed 0 (.placed 0 (.ev (.tick 1))), .placed 1 (.ev .poke),
   .placed 0 (.placed 0 (.ev .poke)), .ev .poke]
def witnessDoublerThenPokedNestedSubsA : List (Path × Subscr) :=
  [([0, 0], .sampled .time .tick), ([0, 0], .each .poke),
   ([0, 1], .each .doubled), ([1], .sampled .time .tick), ([1], .each .poke)]
def witnessDoublerThenPokedNestedSubsB : List (Path × Subscr) :=
  [([0, 0], .sampled .time .tick), ([0, 0], .each .poke),
   ([1], .sampled .time .tick), ([1], .each .poke)]
def witnessDoublerThenPokedNestedSubsC : List (Path × Subscr) :=
  [([0, 0], .sampled .time .tick), ([0, 0], .each .poke),
   ([1], .sampled .time .tick), ([1], .each .poke),
   ([1], .sampled .time .poke)]
def witnessDoublerThenPokedNestedSubsD : List (Path × Subscr) :=
  [([0, 0], .sampled .time .tick), ([0, 0], .each .poke),
   ([0, 1], .each .started), ([1], .sampled .time .tick), ([1], .each .poke)]

example : seeLeft (witnessDoublerThenPoked.first) =
    ([], witnessDoublerThenPokedNestedSubsD, ([], none, [])) := by decide

example : rowRuns seeLeft witnessDoublerThenPoked witnessDoublerThenPokedNestedEvents =
    [[([([0, 1], ⟨1⟩)], witnessDoublerThenPokedNestedSubsA, ([], none, []))],
    [([], witnessDoublerThenPokedNestedSubsB, ([], some 2, []))],
    [],
    [([], witnessDoublerThenPokedNestedSubsC, ([], some 2, [at_ 5 (.tick 1)]))],
    [],
    [([], witnessDoublerThenPokedNestedSubsC, ([at_ 1 (.tick 1)], some 2, [at_ 5 (.tick 1)]))],
    [([], witnessDoublerThenPokedNestedSubsC, ([at_ 1 (.tick 1)], some 2, [at_ 5 (.tick 1), poke]))],
    [([], witnessDoublerThenPokedNestedSubsC, ([at_ 1 (.tick 1), poke], some 2, [at_ 5 (.tick 1), poke]))],
    [([], witnessDoublerThenPokedNestedSubsC, ([at_ 1 (.tick 1), poke, poke], some 2, [at_ 5 (.tick 1), poke])),
     ([], witnessDoublerThenPokedNestedSubsB, ([at_ 1 (.tick 1), poke, poke], some 2,
           [at_ 5 (.tick 1), poke, poke]))]] := by decide

end Tea.RowExamples
