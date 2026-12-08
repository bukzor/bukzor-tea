import Tea.Parent
import Tea.Running
import TeaTrace.Replay

/-! ## The program of `/spec/canvas/`

`python/canvas.py`: the pausable shader canvas, `CANVAS`, and the events of a
browser host its traces hold (`python/tea/browser.py`). Each type and each
machine is beside the Python it transcribes. The machine a trace replays is the
program's run (`Tea.running`). -/

namespace TeaTrace.Canvas
open Lean

/-! ### The events -/

/-- A key's name, as the browser reports it: `" "`, `"r"`.
    `python/tea/browser.py`, `Key`. -/
abbrev Key := String

/-- The events of the traces of `/spec/canvas/`. -/
inductive Event where
  | time (t : Time)
  | started (s : Started)
  /-- `KeyDown(key)`: a key went down. -/
  | keyDown (key : Key)
  /-- `Frame()`: an animation frame, it is time to draw. -/
  | frame
  deriving DecidableEq

/-- The event an instance on the wire writes; or why it is none of these. -/
def Event.read (j : Json) : Except String Event := do
  match ← Wire.toClass j with
  | ("Time", fields) => return .time (← Time.ofFields fields)
  | ("Started", _) => return .started ⟨⟩
  | ("KeyDown", fields) => return .keyDown (← fields.getObjValAs? String "key")
  | ("Frame", _) => return .frame
  | (name, _) => throw s!"{name} is no event of this program"

/-- The classes of events, each a source a subscription may name. -/
inductive Class where
  | time | started | keyDown | frame
  deriving DecidableEq

instance : Wire Class :=
  ⟨fun
    | .time => Wire.aClass "Time"
    | .started => Wire.aClass "Started"
    | .keyDown => Wire.aClass "KeyDown"
    | .frame => Wire.aClass "Frame"⟩

/-- Whether the event `e` is of the class `c`: Python's `isinstance`. -/
def Class.holds : Class → Event → Bool
  | .time, .time _ | .started, .started _ | .keyDown, .keyDown _ | .frame, .frame => true
  | _, _ => false

/-- A browser host gives each event in no place: a part at any index is given
    it as itself. `python/tea/core/par.py`, `Placing.step`. -/
instance : Tea.Places Event := ⟨fun _ e => some e⟩

/-- `Each` and `Sampled`, of these classes. -/
abbrev Builtin := Tea.Builtin Class.holds

/-! ### The keymap -/

/-- `Action = Literal["toggle", "resume", "step", "help"]`. -/
inductive Action where
  | toggle | resume | step | help
  deriving DecidableEq

/-- An elapsed time, in whole ms. `Duration = NewType("Duration", int)`. -/
abbrev Duration := Int

/-- A point in time, in whole ms. `python/tea/core/clock.py`, `Instant`. -/
abbrev Instant := Int

/-- `Lines = tuple[str, ...]`. -/
abbrev Lines := List String

/-- ```python
    @dataclass(frozen=True)
    class Binding:
        key: browser.Key
        action: Action
        description: str
    ``` -/
structure Binding where
  key : Key
  action : Action
  description : String

/-- `Bindings = tuple[Binding, ...]`. -/
abbrev Bindings := List Binding

/-- ```python
    BINDINGS: Bindings = (
        Binding(browser.Key(" "), "toggle", "pause or run"),
        Binding(browser.Key("r"), "resume", "run"),
        Binding(browser.Key("."), "step", "one frame on, paused"),
        Binding(browser.Key("?"), "help", "this help"),
    )
    ``` -/
def bindings : Bindings :=
  [⟨" ", .toggle, "pause or run"⟩,
   ⟨"r", .resume, "run"⟩,
   ⟨".", .step, "one frame on, paused"⟩,
   ⟨"?", .help, "this help"⟩]

/-- ```python
    def keymap(bindings: Bindings, key: browser.Key) -> Action | None:
        return next((b.action for b in bindings if b.key == key), None)
    ```
    The action of the first binding for `key`, or nothing. -/
def keymap (bindings : Bindings) (key : Key) : Option Action :=
  (bindings.find? (·.key == key)).map (·.action)

/-! ### The clock -/

/-- ```python
    @dataclass(frozen=True)
    class Paused:
        shows: Duration  # the time it reads

    @dataclass(frozen=True)
    class Running:
        origin: tea.Instant  # the world's time at which it read zero
        shows: Duration  # the time it read at the latest reading

    type ClockState = Paused | Running
    ``` -/
inductive ClockState where
  | paused (shows : Duration)
  | running (origin : Instant) (shows : Duration)

/-- The time the clock reads: `state.shows`. -/
def ClockState.shows : ClockState → Duration
  | .paused shows | .running _ shows => shows

/-- `ClockMessage = TimeAtAction | TimeAtFrame`: the time, taken at an action
    or at a frame. -/
inductive ClockMessage where
  /-- `TimeAtAction = tea.Sample[tea.Time, Action]`. -/
  | timeAtAction (time : Time) (action : Action)
  /-- `TimeAtFrame = tea.Sample[tea.Time, browser.Frame]`. -/
  | timeAtFrame (time : Time)
  deriving DecidableEq

/-- The subscriptions the clock holds: `Sampled(Time, at=Frame)`, the only
    one. -/
inductive ClockSub where
  | timeAtFrame
  deriving DecidableEq

/-- The `Sampled` a clock's subscription is. -/
def ClockSub.sampled : ClockSub → Builtin
  | .timeAtFrame => .sampled .time .frame

/-- What `Sampled(Time, at=Frame)` gives, as the clock's message: a time taken
    at a frame. It gives nothing else. -/
def ClockMessage.ofSampled : Tea.BuiltinMsg Event → List ClockMessage
  | .sample (.time time) .frame => [.timeAtFrame time]
  | _ => []

/-- A clock's subscription is its `Sampled`, whose samples it gives as the
    clock's messages. -/
instance : Tea.Subscription ClockSub Event ClockMessage Class where
  machine u := (Tea.Subscription.machine u.sampled).seq
    (Mealy.Machine.arr (List.flatMap ClockMessage.ofSampled))
  sources u := Tea.Subscription.sources (E := Event) (M := Tea.BuiltinMsg Event) u.sampled
  samples u := Tea.Subscription.samples (E := Event) (M := Tea.BuiltinMsg Event) u.sampled

instance : Wire ClockSub := ⟨fun u => Wire.write u.sampled⟩

/-- ```python
    @dataclass(frozen=True)
    class Clock(tea.Machine[ClockState, ClockMessage, Duration]):
        step_ms: Duration  # how far "step" moves it

        def init(self) -> ClockState:
            return Paused(Duration(0))

        def update(self, state, message) -> tea.Next[ClockState]:
            match message, state:
                case tea.Sample(tea.Time(now), "toggle"), Running(origin):
                    return Paused(Duration(now - origin)), ()
                case tea.Sample(tea.Time(now), "toggle" | "resume"), Paused(shows):
                    return Running(tea.Instant(now - shows), shows), ()
                case tea.Sample(tea.Time(now), "step"), Running(origin):
                    return Paused(Duration(now - origin + self.step_ms)), ()
                case tea.Sample(_, "step"), Paused(shows):
                    return Paused(Duration(shows + self.step_ms)), ()
                case tea.Sample(tea.Time(now), browser.Frame()), Running(origin):
                    return Running(origin, Duration(now - origin)), ()
                case _:
                    return state, ()

        def view(self, state: ClockState) -> Duration:
            return state.shows

        def subscriptions(self, state) -> Sequence[tea.Subscription[TimeAtFrame]]:
            if isinstance(state, Running):
                return (tea.Sampled(tea.Time, at=browser.Frame),)
            else:
                return ()
    ```
    The only part that knows about pausing. Its view is the time it reads;
    while it runs, it holds the time at each frame. -/
def clock (stepMs : Duration) : Tea.Machine ClockMessage Empty ClockSub Duration where
  State := ClockState
  init := .paused 0
  update state message :=
    match message, state with
    | .timeAtAction ⟨now⟩ .toggle, .running origin _ => (.paused (now - origin), [])
    | .timeAtAction ⟨now⟩ .toggle, .paused shows
    | .timeAtAction ⟨now⟩ .resume, .paused shows => (.running (now - shows) shows, [])
    | .timeAtAction ⟨now⟩ .step, .running origin _ => (.paused (now - origin + stepMs), [])
    | .timeAtAction _ .step, .paused shows => (.paused (shows + stepMs), [])
    | .timeAtFrame ⟨now⟩, .running origin _ => (.running origin (now - origin), [])
    | _, _ => (state, [])
  view state := state.shows
  subscriptions
    | .running .. => [.timeAtFrame]
    | _ => []

/-! ### The shader, and the help -/

/-- ```python
    @dataclass(frozen=True)
    class ShaderUniforms:
        time: Duration
    ```
    The uniforms the shader draws from. -/
structure ShaderUniforms where
  time : Duration

/-- `HelpState = Literal["open", "closed"]`. -/
inductive HelpState where
  | «open» | closed

/-- The subscriptions the help holds: `tea.Subscription[Never]`, none. -/
inductive HelpSub where
  deriving DecidableEq

instance : Tea.Subscription HelpSub Event Action Class where
  machine u := nomatch u
  sources u := nomatch u

instance : Wire HelpSub := ⟨fun u => nomatch u⟩

/-- ```python
    @dataclass(frozen=True)
    class Help(tea.Machine[HelpState, Action, Lines | None]):
        bindings: Bindings

        def init(self) -> HelpState:
            return "closed"

        def update(self, state: HelpState, action: Action) -> tea.Next[HelpState]:
            match action, state:
                case "help", "open":
                    return "closed", ()
                case "help", "closed":
                    return "open", ()
                case _:
                    return state, ()

        def subscriptions(self, state) -> Sequence[tea.Subscription[Never]]:
            return ()

        def view(self, state: HelpState) -> Lines | None:
            if state == "open":
                return tuple(
                    f"{'Space' if b.key == ' ' else b.key}  {b.description}"
                    for b in self.bindings
                )
            else:
                return None
    ``` -/
def help (bindings : Bindings) : Tea.Machine Action Empty HelpSub (Option Lines) where
  State := HelpState
  init := .closed
  update state action :=
    match action, state with
    | .help, .«open» => (.closed, [])
    | .help, .closed => (.«open», [])
    | _, _ => (state, [])
  subscriptions _ := []
  view
    | .«open» => some (bindings.map fun b =>
        s!"{if b.key == " " then "Space" else b.key}  {b.description}")
    | _ => none

/-! ### The canvas -/

/-- The types of the clock: its messages, causes, subscriptions and view. -/
abbrev clockSig : Tea.Sig := ⟨ClockMessage, Empty, ClockSub, Duration⟩

/-- The types of the help. -/
abbrev helpSig : Tea.Sig := ⟨Action, Empty, HelpSub, Option Lines⟩

/-- The types of the canvas's parts, the clock at index 0 and the help at 1. -/
abbrev Parts := Tea.Sig.two clockSig helpSig

/-- `type TimeAtKeyDown = tea.Sample[tea.Time, browser.KeyDown]`: the
    canvas's own message, a time taken at a key-down. -/
structure TimeAtKeyDown where
  reading : Time
  key : Key
  deriving DecidableEq

/-- The subscriptions the canvas holds of its own:
    `Sampled(Time, at=KeyDown)`, the only one. -/
inductive OwnSub where
  | timeAtKeyDown
  deriving DecidableEq

/-- The `Sampled` the canvas's own subscription is. -/
def OwnSub.sampled : OwnSub → Builtin
  | .timeAtKeyDown => .sampled .time .keyDown

/-- What `Sampled(Time, at=KeyDown)` gives, as the canvas's own message: a time
    taken at a key-down. It gives nothing else. -/
def TimeAtKeyDown.ofSampled : Tea.BuiltinMsg Event → List TimeAtKeyDown
  | .sample (.time time) (.keyDown key) => [⟨time, key⟩]
  | _ => []

/-- The canvas's own subscription is its `Sampled`, whose samples it gives as
    the canvas's own messages. -/
instance : Tea.Subscription OwnSub Event TimeAtKeyDown Class where
  machine u := (Tea.Subscription.machine u.sampled).seq
    (Mealy.Machine.arr (List.flatMap TimeAtKeyDown.ofSampled))
  sources u := Tea.Subscription.sources (E := Event) (M := Tea.BuiltinMsg Event) u.sampled
  samples u := Tea.Subscription.samples (E := Event) (M := Tea.BuiltinMsg Event) u.sampled

instance : Wire OwnSub := ⟨fun u => Wire.write u.sampled⟩

/-- A part's subscription, as a row holds it: `InPlace(i, u)`. -/
instance : Wire (Σ i, (Parts i).U) :=
  ⟨fun
    | ⟨0, u⟩ => Wire.inPlace 0 (Wire.write (α := ClockSub) u)
    | ⟨1, u⟩ => Wire.inPlace 1 (Wire.write (α := HelpSub) u)⟩

/-- What the canvas holds: `Sampled(Time, at=KeyDown)`, and what its parts
    hold, each `InPlace` at its part's index. -/
abbrev Sub := OwnSub ⊕ Σ i, (Parts i).U

/-- `Caused = tea.Placed[Literal[0], Never] | tea.Placed[Literal[1], Never]`. -/
instance : Wire (Σ i, (Parts i).C) :=
  ⟨fun
    | ⟨0, c⟩ => Wire.placed 0 (Wire.write (α := Empty) c)
    | ⟨1, c⟩ => Wire.placed 1 (Wire.write (α := Empty) c)⟩

/-- ```python
    @dataclass(frozen=True)
    class View:
        shader: ShaderUniforms
        help: Lines | None
    ``` -/
structure View where
  shader : ShaderUniforms
  help : Option Lines

instance : Wire View :=
  ⟨fun v => Wire.ofClass "View"
    [("shader", Wire.ofClass "ShaderUniforms" [("time", v.shader.time)]),
     ("help", match v.help with
       | none => Json.null
       | some lines => Json.arr (lines.map Json.str).toArray)]⟩

/-- ```python
        handed=lambda sample: (
            (tea.Placed(0, tea.Sample(sample.reading, action)), tea.Placed(1, action))
            if (action := keymap(BINDINGS, sample.at.key)) is not None
            else ()
        ),
    ```
    An action goes, with its time, to the clock, then alone to the help. -/
def handed (sample : TimeAtKeyDown) : List (Σ i, (Parts i).M) :=
  match keymap bindings sample.key with
  | some action => [⟨0, ClockMessage.timeAtAction sample.reading action⟩, ⟨1, action⟩]
  | none => []

/-- ```python
        shows=lambda views: View(ShaderUniforms(views[0].value), views[1].value),
    ``` -/
def shows (views : ∀ i, (Parts i).V) : View := ⟨⟨views 0⟩, views 1⟩

/-- ```python
    CANVAS = tea.Parent(
        tea.MachinePair(
            tea.Monitor("clock", Clock(step_ms=Duration(16))),  # 16 ms: a frame at 60 Hz
            Help(BINDINGS),
        ),
        holds=(tea.Sampled(tea.Time, at=browser.KeyDown),),
        handed=...,
        shows=...,
    )
    ```
    The clock and the help side by side, behind the time at each key-down. The
    monitor `clock` changes no result (`python/tea/record/monitor.py`), so the
    clock is here unmonitored. -/
def canvas : Tea.Machine (TimeAtKeyDown ⊕ Σ i, (Parts i).M) (Σ i, (Parts i).C) Sub View :=
  Tea.parent (Tea.pair (clock 16) (help bindings)) [.timeAtKeyDown] handed shows

/-- The run of `CANVAS`, as the machine its traces replay: what `traces.py`
    monitors is `Running(canvas.CANVAS)`. -/
abbrev running : Tea.Machine Event (Tea.Output (Σ i, (Parts i).C) Sub View) Sub View :=
  Tea.running (E := Event) (S := Class) canvas

/-- How a trace of its run is read and written. -/
def wiring : Wiring Event (Tea.Output (Σ i, (Parts i).C) Sub View) Sub View :=
  .ofWire Event.read

end TeaTrace.Canvas
