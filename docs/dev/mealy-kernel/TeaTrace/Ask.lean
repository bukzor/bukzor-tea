import Tea.Running
import TeaTrace.Replay

/-! ## The programs of `/spec/ask/`

`python/ask.py`: the asker, which asks its host to double each number it is
given and totals the doublings; and the row of two of them
(`MachinePair(Asker(), Asker())`). Each type and each function is beside the
Python it transcribes. The machine a trace replays is the program's run
(`Tea.running`); what a performer gave (`Doubled`) is in the trace, as an event
given to the run. -/

namespace TeaTrace.Ask
open Lean

/-- The events of the traces of `/spec/ask/`: those the host gives (`Time`,
    `Started`) and those the asker's own causes lead to.

    ```python
    @dataclass(frozen=True)
    class Ask:
        """Someone asks that `n` be doubled, and added to the total once doubled."""
        n: int

    @dataclass(frozen=True)
    class Doubled:
        """`n` was doubled, giving `doubled`."""
        n: int
        doubled: int
    ``` -/
inductive Event where
  | time (t : Time)
  | started (s : Started)
  /-- `Ask(n)`. -/
  | ask (n : Int)
  /-- `Doubled(n, doubled)`. -/
  | doubled (n doubled : Int)
  deriving DecidableEq

instance : Wire Event :=
  ⟨fun
    | .time t => Wire.write t
    | .started s => Wire.write s
    | .ask n => Wire.ofClass "Ask" [("n", n)]
    | .doubled n doubled => Wire.ofClass "Doubled" [("n", n), ("doubled", doubled)]⟩

/-- The event an instance on the wire writes; or why it is none of these. -/
def Event.read (j : Json) : Except String Event := do
  match ← Wire.toClass j with
  | ("Time", fields) => return .time (← Time.ofFields fields)
  | ("Started", _) => return .started ⟨⟩
  | ("Ask", fields) => return .ask (← fields.getObjValAs? Int "n")
  | ("Doubled", fields) =>
    return .doubled (← fields.getObjValAs? Int "n") (← fields.getObjValAs? Int "doubled")
  | (name, _) => throw s!"{name} is no event of these programs"

/-- The classes of events the asker names as sources: `Started`, `Ask` and
    `Doubled`. -/
inductive Class where
  | started | ask | doubled
  deriving DecidableEq

instance : Wire Class :=
  ⟨fun
    | .started => Wire.aClass "Started"
    | .ask => Wire.aClass "Ask"
    | .doubled => Wire.aClass "Doubled"⟩

/-- Whether the event `e` is of the class `c`: Python's `isinstance`. -/
def Class.holds : Class → Event → Bool
  | .started, .started _ | .ask, .ask _ | .doubled, .doubled .. => true
  | _, _ => false

/-- `Each(c)`, of these classes. -/
abbrev Sub := Tea.Builtin Class.holds

/-- An event, given by `Each`. A `Sample` is given by a `Sampled`, which the
    asker never holds. -/
abbrev Msg := Tea.BuiltinMsg Event

/-- What the asker causes.

    ```python
    @dataclass(frozen=True)
    class Hello:
        """A note, caused once, at the start."""

    @dataclass(frozen=True)
    class Double:
        """That `n` be doubled. Its result is a `Doubled`."""
        n: int

    @dataclass(frozen=True)
    class Log:
        """A note of `n`, caused at each ask."""
        n: int

    type Caused = Hello | Double | Log
    ``` -/
inductive Caused where
  | hello
  /-- `Double(n)`. -/
  | double (n : Int)
  /-- `Log(n)`. -/
  | log (n : Int)

instance : Wire Caused :=
  ⟨fun
    | .hello => Wire.ofClass "Hello" []
    | .double n => Wire.ofClass "Double" [("n", n)]
    | .log n => Wire.ofClass "Log" [("n", n)]⟩

/-- ```python
    @dataclass(frozen=True)
    class View:
        total: int
    ``` -/
structure View where
  total : Int

instance : Wire View := ⟨fun v => Wire.ofClass "View" [("total", v.total)]⟩

/-- ```python
    @dataclass(frozen=True)
    class Asker(tea.Machine[int, Message, View, Caused]):
        def init(self) -> int:
            return 0

        def update(self, total: int, message: Message) -> tea.Next[int, Caused]:
            match message:
                case tea.Started():
                    return total, (Hello(),)
                case Ask(n):
                    return total, (Double(n), Log(n))
                case Doubled(_, doubled):
                    return total + doubled, ()

        def subscriptions(self, total: int) -> Sequence[tea.Each[Message]]:
            return (tea.Each(tea.Started), tea.Each(Ask), tea.Each(Doubled))

        def view(self, total: int) -> View:
            return View(total)
    ```
    Its state is its total. The Python's `match` has the three cases; the
    fourth here is a message the subscriptions it holds never give (a `Time`,
    or a `Sample`). -/
def asker : Tea.Machine Msg Caused Sub View where
  State := Int
  init := 0
  update total message :=
    match message with
    | .event (.started _) => (total, [.hello])
    | .event (.ask n) => (total, [.double n, .log n])
    | .event (.doubled _ doubled) => (total + doubled, [])
    | _ => (total, [])
  subscriptions _ := [.each .started, .each .ask, .each .doubled]
  view total := ⟨total⟩

/-- The run of the asker, as the machine its trace replays: what `traces.py`
    monitors is `Running(Asker())`. -/
abbrev running : Tea.Machine Event (Tea.Output Caused Sub View) Sub View :=
  Tea.running (E := Event) (S := Class) asker

/-- How a trace of the asker's run is read and written. -/
def wiring : Wiring Event (Tea.Output Caused Sub View) Sub View :=
  .ofWire Event.read

/-! ### Two side by side -/

/-- The types of the asker as a part of a row, whose events may be placed: its
    subscriptions are `Unplaced`. -/
abbrev sig : Tea.Sig := ⟨Msg, Caused, Unplaced Sub, View⟩

/-- `MachinePair(Asker(), Asker())`. -/
def askers := Tea.pair (σ := sig) (τ := sig) (Tea.Unplaced.part asker) (Tea.Unplaced.part asker)

/-- The run of two askers, as the machine its trace replays: what `traces.py`
    monitors is `Running(MachinePair(Asker(), Asker()))`. Its events may be
    placed. -/
def runningAskers :=
  Tea.running (E := Placeable Event) (S := Class) askers

/-- The causes, subscriptions and views of the row of two askers. -/
abbrev PairC := Σ i, (Tea.Sig.two sig sig i).C
abbrev PairU := Σ i, (Tea.Sig.two sig sig i).U
abbrev PairV := ∀ i, (Tea.Sig.two sig sig i).V

/-- A cause of the first or second asker: `Placed(i, cause)`. -/
def Asker.cause : PairC → Json
  | ⟨0, c⟩ => let c : Caused := c; Wire.placed 0 (Wire.write c)
  | ⟨1, c⟩ => let c : Caused := c; Wire.placed 1 (Wire.write c)

/-- A subscription of the first or second asker: `InPlace(i, subscription)`. -/
def Asker.subscription : PairU → Json
  | ⟨0, u⟩ => let u : Unplaced Sub := u; Wire.inPlace 0 (Wire.write u)
  | ⟨1, u⟩ => let u : Unplaced Sub := u; Wire.inPlace 1 (Wire.write u)

/-- The views of the two askers: `Placed(i, view)` for each, in order. -/
def Asker.view (v : PairV) : Json :=
  let first : View := v 0
  let second : View := v 1
  Json.arr #[Wire.placed 0 (Wire.write first), Wire.placed 1 (Wire.write second)]

/-- How a trace of the run of two askers is read and written. -/
def wiringAskers : Wiring (Placeable Event) (Tea.Output PairC PairU PairV) PairU PairV where
  message := Tea.Placeable.read Event.read
  cause o := Wire.ofClass "Output"
    [("caused", Json.arr (o.caused.map Asker.cause).toArray),
     ("subscriptions", Json.arr (o.subscriptions.map Asker.subscription).toArray),
     ("view", Asker.view o.view)]
  subscription := Asker.subscription
  view := Asker.view

end TeaTrace.Ask
