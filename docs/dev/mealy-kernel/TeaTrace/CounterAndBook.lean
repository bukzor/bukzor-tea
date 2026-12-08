import Tea.Running
import TeaTrace.Replay

/-! ## The program of `/spec/counter-and-book/`

`python/counter.py`, `python/book.py` and `python/web.py`: the counter of the
Elm guide's "Buttons", the book of its "HTTP", and what a program may cause on
the web; and `tea.MachinePair(counter.Counter(), book.Book())`, the two side by
side (`Tea.pair`). Each machine is beside the Python it transcribes. A
performer is not part of the program: what the host's gave is in the trace, as
the event `Got`, in the place of the part that caused the `Get`. -/

namespace TeaTrace.CounterAndBook
open Lean Tea

/-- The events of the trace of `/spec/counter-and-book/`, in no place: the
    classes of `counter.py` and `web.py`, and the clock's and the start's. -/
inductive Event where
  | time (t : Time)
  | started (s : Started)
  /-- `Increment()`: the "+" button was clicked. -/
  | increment
  /-- `Decrement()`: the "-" button was clicked. -/
  | decrement
  /-- `Got(url, text)`: the text at `url` was got: `text`. -/
  | got (url text : String)
  /-- `GetFailed(url)`: the text at `url` could not be got. -/
  | getFailed (url : String)
  deriving DecidableEq

instance : Wire Event :=
  ⟨fun
    | .time t => Wire.write t
    | .started s => Wire.write s
    | .increment => Wire.ofClass "Increment" []
    | .decrement => Wire.ofClass "Decrement" []
    | .got url text => Wire.ofClass "Got" [("url", url), ("text", text)]
    | .getFailed url => Wire.ofClass "GetFailed" [("url", url)]⟩

/-- The event an instance on the wire writes; or why it is none of these. -/
def Event.read (j : Json) : Except String Event := do
  match ← Wire.toClass j with
  | ("Time", fields) => return .time (← Time.ofFields fields)
  | ("Started", _) => return .started ⟨⟩
  | ("Increment", _) => return .increment
  | ("Decrement", _) => return .decrement
  | ("Got", fields) =>
    return .got (← fields.getObjValAs? String "url") (← fields.getObjValAs? String "text")
  | ("GetFailed", fields) => return .getFailed (← fields.getObjValAs? String "url")
  | (name, _) => throw s!"{name} is no event of this program"

/-- The classes of events, each a source a subscription may name. -/
inductive Class where
  | started | increment | decrement | got | getFailed
  deriving DecidableEq

instance : Wire Class :=
  ⟨fun
    | .started => Wire.aClass "Started"
    | .increment => Wire.aClass "Increment"
    | .decrement => Wire.aClass "Decrement"
    | .got => Wire.aClass "Got"
    | .getFailed => Wire.aClass "GetFailed"⟩

/-- Whether the event `e` is of the class `c`: Python's `isinstance`. -/
def Class.holds : Class → Event → Bool
  | .started, .started _ | .increment, .increment | .decrement, .decrement
  | .got, .got .. | .getFailed, .getFailed _ => true
  | _, _ => false

/-- `Each(c)`, of these classes. -/
abbrev Sub := Builtin Class.holds

/-- An event, given by `Each`. -/
abbrev Msg := BuiltinMsg Event

/-! ### The counter -/

/-- ```python
    @dataclass(frozen=True)
    class Button:
        label: str
        clicked: Message
    ```
    A button labelled `label`: a click on it gives `clicked`, an `Increment` or
    a `Decrement`. -/
structure Button where
  label : String
  clicked : Event

instance : Wire Button :=
  ⟨fun b => Wire.ofClass "Button" [("label", b.label), ("clicked", Wire.write b.clicked)]⟩

/-- A count between two buttons: `(Button, int, Button)`. -/
structure Buttons where
  decrement : Button
  count : Int
  increment : Button

instance : Wire Buttons :=
  ⟨fun v => Json.arr #[Wire.write v.decrement, v.count, Wire.write v.increment]⟩

/-- ```python
    @dataclass(frozen=True)
    class Counter(tea.Machine[int, Message, tuple[Button, int, Button]]):
        def init(self) -> int:
            return 0
        def update(self, count: int, message: Message) -> tea.Next[int]:
            match message:
                case Increment():
                    return count + 1, ()
                case Decrement():
                    return count - 1, ()
        def subscriptions(self, count: int) -> Sequence[tea.Each[Message]]:
            return (tea.Each(Increment), tea.Each(Decrement))
        def view(self, count: int) -> tuple[Button, int, Button]:
            return (Button("-", Decrement()), count, Button("+", Increment()))
    ```
    Its messages are those of `Each`, of any event; it holds only `Increment`
    and `Decrement`, so the last branch of `update` is never taken. -/
def counter : Machine Msg Empty Sub Buttons where
  State := Int
  init := 0
  update count message :=
    match message with
    | .event .increment => (count + 1, [])
    | .event .decrement => (count - 1, [])
    | _ => (count, [])
  subscriptions _ := [.each .increment, .each .decrement]
  view count := ⟨⟨"-", .decrement⟩, count, ⟨"+", .increment⟩⟩

/-! ### The book -/

/-- ```python
    URL = web.Url("https://elm-lang.org/assets/public-opinion.txt")
    ```
-/
def url : String := "https://elm-lang.org/assets/public-opinion.txt"

/-- ```python
    @dataclass(frozen=True)
    class Get:
        url: Url
    ```
    That the text at `url` be got. What follows is a `Got` or a `GetFailed`. -/
structure Get where
  url : String

instance : Wire Get := ⟨fun g => Wire.ofClass "Get" [("url", g.url)]⟩

/-- ```python
    type State = Failure | Loading | Success
    ``` -/
inductive State where
  /-- `Failure()` -/
  | failure
  /-- `Loading()` -/
  | loading
  /-- `Success(full_text)` -/
  | success (fullText : String)

/-- ```python
    @dataclass(frozen=True)
    class Book(tea.Machine[State, Message, str, web.Get]):
        def init(self) -> State:
            return Loading()
        def update(self, state: State, message: Message) -> tea.Next[State, web.Get]:
            match message:
                case tea.Started():
                    return state, (web.Get(URL),)
                case web.Got(_, full_text):
                    return Success(full_text), ()
                case web.GetFailed():
                    return Failure(), ()
        def subscriptions(self, state: State) -> Sequence[tea.Each[Message]]:
            return (tea.Each(tea.Started), tea.Each(web.Got), tea.Each(web.GetFailed))
        def view(self, state: State) -> str:
            match state:
                case Failure():
                    return "I was unable to load your book."
                case Loading():
                    return "Loading..."
                case Success(full_text):
                    return full_text
    ```
    Its messages are those of `Each`, of any event; it holds only `Started`,
    `Got` and `GetFailed`, so the last branch of `update` is never taken. -/
def book : Machine Msg Get Sub String where
  State := State
  init := .loading
  update state message :=
    match message with
    | .event (.started _) => (state, [⟨url⟩])
    | .event (.got _ fullText) => (.success fullText, [])
    | .event (.getFailed _) => (.failure, [])
    | _ => (state, [])
  subscriptions _ := [.each .started, .each .got, .each .getFailed]
  view state :=
    match state with
    | .failure => "I was unable to load your book."
    | .loading => "Loading..."
    | .success fullText => fullText

/-! ### The two side by side -/

/-- The types of the counter as a part of a row of events that may be placed,
    and of the book. -/
abbrev counterSig : Sig := ⟨Msg, Empty, Unplaced Sub, Buttons⟩

abbrev bookSig : Sig := ⟨Msg, Get, Unplaced Sub, String⟩

/-- The types of the row's two parts. -/
abbrev Row : Fin 2 → Sig := Sig.two counterSig bookSig

/-- ```python
    tea.MachinePair(counter.Counter(), book.Book())
    ``` -/
def counterAndBook : Machine (Σ i, (Row i).M) (Σ i, (Row i).C) (Σ i, (Row i).U) (∀ i, (Row i).V) :=
  pair (σ := counterSig) (τ := bookSig) (Tea.Unplaced.part counter) (Tea.Unplaced.part book)

/-- The messages of the row are written as `Placed`; they are never written
    by a trace, but its causes and subscriptions are. -/
instance : Wire (Σ i, (Row i).C) :=
  ⟨fun
    | ⟨0, c⟩ => Wire.placed 0 (Wire.write (α := Empty) c)
    | ⟨1, c⟩ => Wire.placed 1 (Wire.write (α := Get) c)⟩

/-- A subscription of the row is its part's, `InPlace`. -/
instance : Wire (Σ i, (Row i).U) :=
  ⟨fun
    | ⟨0, u⟩ => Wire.inPlace 0 (Wire.write (α := Unplaced Sub) u)
    | ⟨1, u⟩ => Wire.inPlace 1 (Wire.write (α := Unplaced Sub) u)⟩

/-- The views of a row are each part's, `Placed` at its index. -/
instance : Wire (∀ i, (Row i).V) :=
  ⟨fun v => Json.arr #[Wire.placed 0 (Wire.write (α := Buttons) (v 0)),
    Wire.placed 1 (Json.str (v 1))]⟩

/-- The run of the program, as the machine its trace replays: what `traces.py`
    monitors is `Running(MachinePair(Counter(), Book()))`. -/
def running : Machine (Placeable Event)
    (Output (Σ i, (Row i).C) (Σ i, (Row i).U) (∀ i, (Row i).V))
    (Σ i, (Row i).U) (∀ i, (Row i).V) :=
  Tea.running (E := Placeable Event) (S := Class) counterAndBook

/-- How a trace of the run is read and written. -/
def wiring : Wiring (Placeable Event)
    (Output (Σ i, (Row i).C) (Σ i, (Row i).U) (∀ i, (Row i).V))
    (Σ i, (Row i).U) (∀ i, (Row i).V) :=
  .ofWire (Tea.Placeable.read Event.read)

end TeaTrace.CounterAndBook
