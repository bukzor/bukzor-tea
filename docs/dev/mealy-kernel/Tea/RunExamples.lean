import Tea.Run

/-! ## `Run` at the Python's pinned cases

Each case of `DescribeRun` in `python/tea/core/run_test.py` that pins what a
run gives, written again over small concrete types, with its program and events
and the messages the program is given. Each is checked by `decide`. A run is
watched by `monitor`, as the Python's test watches it with `Monitor`. -/

namespace Tea.RunExamples

/-- The events: `python/tea/fixtures.py` and `python/tea/host.py`. -/
inductive Ev where
  | time (ms : Nat)
  | tick (n : Nat)
  | tock (n : Nat)
  | poke
  | started
  | doubled (n d : Nat)
  | position (x : Nat)
  deriving DecidableEq, Repr

/-- The classes of events a subscription names. A tock is a tick; `object` is
    every event. -/
inductive Cls where
  | time | tick | tock | poke | started | doubled | position | object
  deriving DecidableEq, Repr

/-- Whether an event is of a class: `isinstance`. -/
def Cls.holds : Cls → Ev → Bool
  | .time, .time _ => true
  | .tick, .tick _ => true
  | .tick, .tock _ => true
  | .tock, .tock _ => true
  | .poke, .poke => true
  | .started, .started => true
  | .doubled, .doubled _ _ => true
  | .position, .position _ => true
  | .object, _ => true
  | _, _ => false

/-- The messages: an event as itself, or a sample of the time at an event. -/
inductive Msg where
  | event (e : Ev)
  | sample (reading takenAt : Ev)
  deriving DecidableEq, Repr

/-- The subscriptions: `Each(source)` and `Sampled(source, at=at)`. -/
inductive Subscr where
  | each (source : Cls)
  | sampled (source atClass : Cls)
  deriving DecidableEq, Repr

instance : Subscription Subscr Ev Msg Cls where
  machine
    | .each c => (eachOf c.holds).seq (Mealy.Machine.arr (List.map Msg.event))
    | .sampled d x => (sampled d.holds x.holds).seq
        (Mealy.Machine.arr (List.map fun s => Msg.sample s.reading s.takenAt))
  sources
    | .each c => [c]
    | .sampled d x => [d, x]

/-- The program, and every message it was given, in order: `Monitor`. -/
def monitor {M C U V : Type} (P : Machine M C U V) : Machine M C U V where
  State := P.State × List M
  init := (P.init, [])
  update st m := (((P.update st.1 m).1, st.2 ++ [m]), (P.update st.1 m).2)
  view st := P.view st.1
  subscriptions st := P.subscriptions st.1

/-- The state a mealy machine reaches, from a state, at a list of inputs. -/
def stateAfter {I O : Type} (R : Mealy.Machine I O) : R.State → List I → R.State
  | s, [] => s
  | s, e :: es => stateAfter R (R.step e s).2 es

/-- Each message `P` is given, in order, while its run steps at `events`:
    As `given_at` of the Python's test. -/
def given_at {C V : Type} (P : Machine Msg C Subscr V) (events : List Ev) : List Msg :=
  let R := Run (E := Ev) (S := Cls) (monitor P)
  (stateAfter R R.init events).1.2

/-- A program that keeps every message it is given, as its view, and holds
    what `holds` gives at them. Its state is those messages. -/
def keeping (holds : List Msg → List Subscr) : Machine Msg Unit Subscr (List Msg) where
  State := List Msg
  init := []
  update seen m := (seen ++ [m], [])
  view seen := seen
  subscriptions := holds

def time (ms : Nat) : Msg := .event (.time ms)
def tick (n : Nat) : Msg := .event (.tick n)
def tock (n : Nat) : Msg := .event (.tock n)
def poke : Msg := .event .poke
def started : Msg := .event .started
def position (x : Nat) : Msg := .event (.position x)
/-- The time `ms` taken at the event `e`. -/
def at_ (ms : Nat) (e : Ev) : Msg := .sample (.time ms) e

/-- `Witness`: the time at each tick, and each poke. -/
def witness : Machine Msg Unit Subscr (List Msg) :=
  keeping fun _ => [.sampled .time .tick, .each .poke]

/-- `UntilPoked`: a witness that holds the time at each tick only until it is
    poked. -/
def untilPoked : Machine Msg Unit Subscr (List Msg) :=
  keeping fun seen =>
    if seen.contains poke then [.each .poke] else [.sampled .time .tick, .each .poke]

/-- `Twice`: a witness that holds each of its subscriptions twice, and the time
    at each tock as well. -/
def twice : Machine Msg Unit Subscr (List Msg) :=
  keeping fun _ =>
    [.sampled .time .tick, .each .poke, .sampled .time .tick, .each .poke,
     .sampled .time .tock]

/-- `TimeAtEveryEvent`: the time at every event. -/
def timeAtEveryEvent : Machine Msg Unit Subscr (List Msg) :=
  keeping fun _ => [.sampled .time .object]

/-- `TimeAtEveryEventOnceTicked`: each tick and the time at each tick; once
    ticked, the time at every event instead. -/
def timeAtEveryEventOnceTicked : Machine Msg Unit Subscr (List Msg) :=
  keeping fun seen =>
    if seen.isEmpty then [.each .tick, .sampled .time .tick]
    else [.sampled .time .object]

/-- `TimesPokesOnceTicked`: each poke, and the time at each tick; from its
    first message to its second poke, the time at each poke too. -/
def timesPokesOnceTicked : Machine Msg Unit Subscr (List Msg) :=
  keeping fun seen =>
    if !seen.isEmpty && seen.count poke < 2
    then [.sampled .time .tick, .each .poke, .sampled .time .poke]
    else [.sampled .time .tick, .each .poke]

/-- `TimeAtTickFromAReading`: each reading of the time and each poke; and the
    time at each tick while the last message it was given is a reading. -/
def timeAtTickFromAReading : Machine Msg Unit Subscr (List Msg) :=
  keeping fun seen =>
    match seen.getLast? with
    | some (.event (.time _)) => [.each .time, .each .poke, .sampled .time .tick]
    | _ => [.each .time, .each .poke]

/-- `HeldAgainWithinAnEvent`: each position, and the latest tick at each
    position; and the latest tick at each poke, but not just after a position.
    So at a position, once it has seen a tick, the position drops the latest
    tick at each poke, and the tick at that position takes it up again, within
    one event. -/
def heldAgainWithinAnEvent : Machine Msg Unit Subscr (List Msg) :=
  keeping fun seen =>
    match seen.getLast? with
    | some (.event (.position _)) => [.each .position, .sampled .tick .position]
    | _ => [.each .position, .sampled .tick .position, .sampled .tick .poke]

/-- What `FirstDoubled` has reached: not yet started; started, and waiting; or
    the first doubled. -/
inductive Doubling where
  | unstarted
  | started
  | first (doubled : Nat)

/-- `Double`: that `n` be doubled. -/
structure Double where
  n : Nat
  deriving DecidableEq, Repr

/-- `FirstDoubled`: at the start it causes each of `ns` to be doubled, and keeps
    the first doubled. It holds the start until then, and `Doubled` from then
    until it has one. -/
def firstDoubled (ns : List Nat) : Machine Msg Double Subscr (Option Nat) where
  State := Doubling
  init := .unstarted
  update s
    | .event .started => (.started, ns.map Double.mk)
    | .event (.doubled _ d) => (.first d, [])
    | _ => (s, [])
  view
    | .first d => some d
    | _ => none
  subscriptions
    | .unstarted => [.each .started]
    | .started => [.each .doubled]
    | .first _ => []

/-- `TICKS_AND_POKES_TOGETHER`. -/
def ticksAndPokesTogether : List Ev :=
  [.time 100, .tick 7, .poke, .tick 8, .time 200, .poke, .tick 9, .poke, .tock 10]

/-- `begin`: each subscription held at its first state, and the output of the
    first state, which holds the program's subscriptions there. -/
example : (Run (E := Ev) (S := Cls) witness).init.2.subscriptions =
    [Subscr.sampled .time .tick, .each .poke] := by decide

example : witness.first.subscriptions = [Subscr.sampled .time .tick, .each .poke] := by
  decide

/-- "ticks and pokes together" -/
example : given_at witness ticksAndPokesTogether =
    [at_ 100 (.tick 7), poke, at_ 100 (.tick 8),
     poke, at_ 200 (.tick 9), poke,
     at_ 200 (.tock 10)] := by decide

/-- "a sample dropped at its turn" -/
example : given_at untilPoked ticksAndPokesTogether =
    [at_ 100 (.tick 7), poke, poke, poke] := by decide

/-- "a sample dropped at its turn, though one taken up then gives it" -/
example : given_at timeAtEveryEventOnceTicked [.time 100, .tick 1] = [tick 1] := by
  decide

/-- "each subscription held twice" -/
example : given_at twice ticksAndPokesTogether =
    [at_ 100 (.tick 7), poke, at_ 100 (.tick 8),
     poke, at_ 200 (.tick 9), poke,
     at_ 200 (.tock 10)] := by decide

/-- "a sample held or dropped by the message before" -/
example : given_at timesPokesOnceTicked
    [.time 100, .tick 1, .time 200, .poke, .poke] =
    [at_ 100 (.tick 1), poke, at_ 200 .poke, poke] := by decide

/-- "a sample taken at every event, readings among them" -/
example : given_at timeAtEveryEvent (.time 0 :: .started :: ticksAndPokesTogether) =
    [at_ 0 .started,
     at_ 100 (.tick 7), at_ 100 .poke, at_ 100 (.tick 8),
     at_ 200 .poke, at_ 200 (.tick 9), at_ 200 .poke,
     at_ 200 (.tock 10)] := by decide

/-- "a sample dropped and taken up again within an event, started again" -/
example : given_at heldAgainWithinAnEvent [.tick 1, .position 0, .poke] =
    [position 0, .sample (.tick 1) (.position 0)] := by decide

/-- "a sample held at every call of an event, kept" -/
example : given_at heldAgainWithinAnEvent [.tick 1, .position 0, .position 1] =
    [position 0, .sample (.tick 1) (.position 0),
     position 1, .sample (.tick 1) (.position 1)] := by decide

/-- "no event of a class it no longer holds" -/
example : given_at (firstDoubled [1, 2]) [.started, .doubled 1 2, .doubled 2 4] =
    [started, .event (.doubled 1 2)] := by decide

/-- "it starts a sampled taken up at a reading having seen none" -/
example : given_at timeAtTickFromAReading
    [.time 0, .started,
     .time 100, .tick 7, .time 100, .poke, .time 100, .tick 8,
     .time 200, .poke, .time 200, .tick 9, .time 200, .poke,
     .time 200, .tock 10] =
    [time 0, time 100, at_ 100 (.tick 7), time 100, poke,
     time 100, time 200, poke, time 200, time 200, poke,
     time 200] := by decide

/-! ## Each output of a run, whole

For each case above, what `begin` gives and what each event gives: every output
of `(Run P).run events`, with what the call caused, the subscriptions then held
and the view. The values are the Python's, as `trash/027k/run_transcribe.py`
prints them from `tea.core.run.begin` and `Run.step` over the same program and
events (`/python/tea/core/run_test.py`), as exported at `7876410`; a `Subs` is a
list of subscriptions that appears more than once in a case. -/

/-- An output as a triple, which Lean can compare. -/
def whole {C U V : Type} (o : Output C U V) : List C × List U × V :=
  (o.caused, o.subscriptions, o.view)

/-- What a run gives at each event, each output whole: one list of outputs per
    event. -/
def runs {C V : Type} (P : Machine Msg C Subscr V) (events : List Ev) :
    List (List (List C × List Subscr × V)) :=
  ((Run (E := Ev) (S := Cls) P).run events).map (·.map whole)

-- witness
def witnessEvents : List Ev :=
  [(.time 100), (.tick 7), .poke, (.tick 8), (.time 200), .poke, (.tick 9),
   .poke, (.tock 10)]
def witnessSubsA : List Subscr :=
  [.sampled .time .tick, .each .poke]

example : whole witness.first =
    ([], witnessSubsA, []) := by decide

example : runs witness witnessEvents =
    [[],
    [([], witnessSubsA, [at_ 100 (.tick 7)])],
    [([], witnessSubsA, [at_ 100 (.tick 7), poke])],
    [([], witnessSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8)])],
    [],
    [([], witnessSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke])],
    [([], witnessSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke,
                          at_ 200 (.tick 9)])],
    [([], witnessSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke,
                          at_ 200 (.tick 9), poke])],
    [([], witnessSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke,
                          at_ 200 (.tick 9), poke, at_ 200 (.tock 10)])]] := by decide

-- untilPoked
def untilPokedEvents : List Ev :=
  [(.time 100), (.tick 7), .poke, (.tick 8), (.time 200), .poke, (.tick 9),
   .poke, (.tock 10)]
def untilPokedSubsA : List Subscr :=
  [.sampled .time .tick, .each .poke]
def untilPokedSubsB : List Subscr :=
  [.each .poke]

example : whole untilPoked.first =
    ([], untilPokedSubsA, []) := by decide

example : runs untilPoked untilPokedEvents =
    [[],
    [([], untilPokedSubsA, [at_ 100 (.tick 7)])],
    [([], untilPokedSubsB, [at_ 100 (.tick 7), poke])],
    [],
    [],
    [([], untilPokedSubsB, [at_ 100 (.tick 7), poke, poke])],
    [],
    [([], untilPokedSubsB, [at_ 100 (.tick 7), poke, poke, poke])],
    []] := by decide

-- timeAtEveryEventOnceTicked
def timeAtEveryEventOnceTickedEvents : List Ev :=
  [(.time 100), (.tick 1)]
def timeAtEveryEventOnceTickedSubsA : List Subscr :=
  [.sampled .time .object]
def timeAtEveryEventOnceTickedSubsB : List Subscr :=
  [.each .tick, .sampled .time .tick]

example : whole timeAtEveryEventOnceTicked.first =
    ([], timeAtEveryEventOnceTickedSubsB, []) := by decide

example : runs timeAtEveryEventOnceTicked timeAtEveryEventOnceTickedEvents =
    [[],
    [([], timeAtEveryEventOnceTickedSubsA, [tick 1])]] := by decide

-- twice
def twiceEvents : List Ev :=
  [(.time 100), (.tick 7), .poke, (.tick 8), (.time 200), .poke, (.tick 9),
   .poke, (.tock 10)]
def twiceSubsA : List Subscr :=
  [.sampled .time .tick, .each .poke, .sampled .time .tick, .each .poke,
   .sampled .time .tock]

example : whole twice.first =
    ([], twiceSubsA, []) := by decide

example : runs twice twiceEvents =
    [[],
    [([], twiceSubsA, [at_ 100 (.tick 7)])],
    [([], twiceSubsA, [at_ 100 (.tick 7), poke])],
    [([], twiceSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8)])],
    [],
    [([], twiceSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke])],
    [([], twiceSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke,
                        at_ 200 (.tick 9)])],
    [([], twiceSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke,
                        at_ 200 (.tick 9), poke])],
    [([], twiceSubsA, [at_ 100 (.tick 7), poke, at_ 100 (.tick 8), poke,
                        at_ 200 (.tick 9), poke, at_ 200 (.tock 10)])]] := by decide

-- timesPokesOnceTicked
def timesPokesOnceTickedEvents : List Ev :=
  [(.time 100), (.tick 1), (.time 200), .poke, .poke]
def timesPokesOnceTickedSubsA : List Subscr :=
  [.sampled .time .tick, .each .poke, .sampled .time .poke]
def timesPokesOnceTickedSubsB : List Subscr :=
  [.sampled .time .tick, .each .poke]

example : whole timesPokesOnceTicked.first =
    ([], timesPokesOnceTickedSubsB, []) := by decide

example : runs timesPokesOnceTicked timesPokesOnceTickedEvents =
    [[],
    [([], timesPokesOnceTickedSubsA, [at_ 100 (.tick 1)])],
    [],
    [([], timesPokesOnceTickedSubsA, [at_ 100 (.tick 1), poke]),
     ([], timesPokesOnceTickedSubsA, [at_ 100 (.tick 1), poke, at_ 200 .poke])],
    [([], timesPokesOnceTickedSubsB, [at_ 100 (.tick 1), poke, at_ 200 .poke,
                                       poke])]] := by decide

-- timeAtEveryEvent
def timeAtEveryEventEvents : List Ev :=
  [(.time 0), .started, (.time 100), (.tick 7), .poke, (.tick 8), (.time 200),
   .poke, (.tick 9), .poke, (.tock 10)]
def timeAtEveryEventSubsA : List Subscr :=
  [.sampled .time .object]

example : whole timeAtEveryEvent.first =
    ([], timeAtEveryEventSubsA, []) := by decide

example : runs timeAtEveryEvent timeAtEveryEventEvents =
    [[],
    [([], timeAtEveryEventSubsA, [at_ 0 .started])],
    [],
    [([], timeAtEveryEventSubsA, [at_ 0 .started, at_ 100 (.tick 7)])],
    [([], timeAtEveryEventSubsA, [at_ 0 .started, at_ 100 (.tick 7),
                                   at_ 100 .poke])],
    [([], timeAtEveryEventSubsA, [at_ 0 .started, at_ 100 (.tick 7),
                                   at_ 100 .poke, at_ 100 (.tick 8)])],
    [],
    [([], timeAtEveryEventSubsA, [at_ 0 .started, at_ 100 (.tick 7),
                                   at_ 100 .poke, at_ 100 (.tick 8),
                                   at_ 200 .poke])],
    [([], timeAtEveryEventSubsA, [at_ 0 .started, at_ 100 (.tick 7),
                                   at_ 100 .poke, at_ 100 (.tick 8),
                                   at_ 200 .poke, at_ 200 (.tick 9)])],
    [([], timeAtEveryEventSubsA, [at_ 0 .started, at_ 100 (.tick 7),
                                   at_ 100 .poke, at_ 100 (.tick 8),
                                   at_ 200 .poke, at_ 200 (.tick 9),
                                   at_ 200 .poke])],
    [([], timeAtEveryEventSubsA, [at_ 0 .started, at_ 100 (.tick 7),
                                   at_ 100 .poke, at_ 100 (.tick 8),
                                   at_ 200 .poke, at_ 200 (.tick 9),
                                   at_ 200 .poke, at_ 200 (.tock 10)])]] := by decide

-- firstDoubled
def firstDoubledEvents : List Ev :=
  [.started, (.doubled 1 2), (.doubled 2 4)]
def firstDoubledSubsA : List Subscr :=
  [.each .doubled]
def firstDoubledSubsB : List Subscr :=
  []
def firstDoubledSubsC : List Subscr :=
  [.each .started]

example : whole (firstDoubled [1, 2]).first =
    ([], firstDoubledSubsC, none) := by decide

example : runs (firstDoubled [1, 2]) firstDoubledEvents =
    [[([⟨1⟩, ⟨2⟩], firstDoubledSubsA, none)],
    [([], firstDoubledSubsB, some 2)],
    []] := by decide

-- timeAtTickFromAReading
def timeAtTickFromAReadingEvents : List Ev :=
  [(.time 0), .started, (.time 100), (.tick 7), (.time 100), .poke,
   (.time 100), (.tick 8), (.time 200), .poke, (.time 200), (.tick 9),
   (.time 200), .poke, (.time 200), (.tock 10)]
def timeAtTickFromAReadingSubsA : List Subscr :=
  [.each .time, .each .poke, .sampled .time .tick]
def timeAtTickFromAReadingSubsB : List Subscr :=
  [.each .time, .each .poke]

example : whole timeAtTickFromAReading.first =
    ([], timeAtTickFromAReadingSubsB, []) := by decide

example : runs timeAtTickFromAReading timeAtTickFromAReadingEvents =
    [[([], timeAtTickFromAReadingSubsA, [time 0])],
    [],
    [([], timeAtTickFromAReadingSubsA, [time 0, time 100])],
    [([], timeAtTickFromAReadingSubsB, [time 0, time 100, at_ 100 (.tick 7)])],
    [([], timeAtTickFromAReadingSubsA, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100])],
    [([], timeAtTickFromAReadingSubsB, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke])],
    [([], timeAtTickFromAReadingSubsA, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke, time 100])],
    [],
    [([], timeAtTickFromAReadingSubsA, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke, time 100, time 200])],
    [([], timeAtTickFromAReadingSubsB, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke, time 100, time 200,
                                         poke])],
    [([], timeAtTickFromAReadingSubsA, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke, time 100, time 200,
                                         poke, time 200])],
    [],
    [([], timeAtTickFromAReadingSubsA, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke, time 100, time 200,
                                         poke, time 200, time 200])],
    [([], timeAtTickFromAReadingSubsB, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke, time 100, time 200,
                                         poke, time 200, time 200, poke])],
    [([], timeAtTickFromAReadingSubsA, [time 0, time 100, at_ 100 (.tick 7),
                                         time 100, poke, time 100, time 200,
                                         poke, time 200, time 200, poke,
                                         time 200])],
    []] := by decide

-- heldAgainWithinAnEvent
def heldAgainWithinAnEventDroppedEvents : List Ev :=
  [(.tick 1), (.position 0), .poke]
def heldAgainWithinAnEventKeptEvents : List Ev :=
  [(.tick 1), (.position 0), (.position 1)]
def heldAgainWithinAnEventSubsA : List Subscr :=
  [.each .position, .sampled .tick .position]
def heldAgainWithinAnEventSubsB : List Subscr :=
  [.each .position, .sampled .tick .position, .sampled .tick .poke]

example : whole heldAgainWithinAnEvent.first =
    ([], heldAgainWithinAnEventSubsB, []) := by decide

example : runs heldAgainWithinAnEvent heldAgainWithinAnEventDroppedEvents =
    [[],
    [([], heldAgainWithinAnEventSubsA, [position 0]),
     ([], heldAgainWithinAnEventSubsB, [position 0,
                                        .sample (.tick 1) (.position 0)])],
    []] := by decide

example : runs heldAgainWithinAnEvent heldAgainWithinAnEventKeptEvents =
    [[],
    [([], heldAgainWithinAnEventSubsA, [position 0]),
     ([], heldAgainWithinAnEventSubsB, [position 0,
                                        .sample (.tick 1) (.position 0)])],
    [([], heldAgainWithinAnEventSubsA, [position 0,
                                        .sample (.tick 1) (.position 0),
                                        position 1]),
     ([], heldAgainWithinAnEventSubsB, [position 0,
                                        .sample (.tick 1) (.position 0),
                                        position 1,
                                        .sample (.tick 1) (.position 1)])]] := by decide

end Tea.RunExamples
