import Tea.Run

/-! ## `Run` at the Python's pinned cases

Each case of `DescribeRun` in `python/tea/run_test.py` that pins what a run
gives, written again over small concrete types, with its program and events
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
  deriving DecidableEq, Repr

/-- The classes of events a subscription names. A tock is a tick; `object` is
    every event. -/
inductive Cls where
  | time | tick | tock | poke | started | doubled | object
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
  isOf e c := c.holds e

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

/-- What `FirstDoubled` has reached: not yet started; started, and waiting; or
    the first doubled. -/
inductive Doubling where
  | unstarted
  | started
  | first (doubled : Nat)

/-- `FirstDoubled`: at the start it causes each of `ns` to be doubled, and keeps
    the first doubled. It holds the start until then, and `Doubled` from then
    until it has one. -/
def firstDoubled (ns : List Nat) : Machine Msg Nat Subscr (Option Nat) where
  State := Doubling
  init := .unstarted
  update s
    | .event .started => (.started, ns)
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

end Tea.RunExamples
