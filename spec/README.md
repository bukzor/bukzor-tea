# The spec: a TEA program, its loop, and its traces

Three implementations are built from this page: one in Lean, on the `Machine`
record of [the kernel][machine], one in Python and one in TypeScript. They agree
when each [replays](#replaying-a-trace) the same trace files. [The pausable
canvas][canvas] is one program carried the whole way.

The vocabulary is [the ledger's][ledger]: an edge port carries occurrences that
each matter, exactly once and in order, and a level port carries a current
value, whose intermediate values may be skipped. The signatures are Python, for
reading, and each class is a frozen dataclass. An implementation's own names are
its own; the keys of a trace are fixed.

## Data

Every value that crosses a port is data, and so is every value in a trace:

```python
type Data = None | bool | int | str | list[Data] | dict[str, Data]
```

- Data holds no function, no handle and no float. An `int` lies between
  `-(2**53 - 1)` and `2**53 - 1`, so it is exact as a Lean `Int`, a Python `int`
  and a TypeScript `number`. A program that needs a fraction carries a scaled
  integer: milliseconds, not seconds.
- Two data are equal when they are the same kind of JSON value and:
  - `null`, booleans, integers: they are the same value. `true` is not `1`.
  - strings: the same sequence of Unicode code points, with no normalization.
  - lists: the same length, and equal item by item, in order.
  - dicts: the same keys, and equal values at each key, in any key order.
- A program's state is not data. It is any value the host language can hold; it
  never crosses a port and never appears in a trace.

> [!TODO] The owner's ruling of 2026-12-04, sensatim: whole numbers only binds
> traces and conformance. Whether an end-user's program may carry a fraction is
> undetermined. Narrow "Data holds no float" to say so.

## A program

```python
class Msg:  # an edge-input
    route: str  # where it enters the program: "/key"
    value: Data

class Cmd:  # an edge-output
    request: Data
    reply: str | None  # the route its outcome returns on; None: no outcome wanted

class Program[State]:
    init: tuple[State, list[Cmd]]
    update: Callable[[State, Msg, Data], tuple[State, list[Cmd]]]  # the step-fn
    subscriptions: Callable[[State, Data], Data]  # a level-output
    view: Callable[[State, Data], Data]  # a level-output
```

These are the four parts of The Elm Architecture (TEA), under its names; its
Model is `State`.

- The last argument of all three functions is the level-input, which TEA lacks:
  one value that always exists and is cheap to read, such as the current time,
  sampled once for each call. In TEA the time reaches `update` as a message, one
  message after the program asks. Here `update` has it in the same call as the
  message that needs it.
- The three functions are pure and total: they read no clock, no entropy and no
  I/O. A program states which messages and level-inputs it accepts, and a trace
  of it holds no others. Given any other message, `update` returns its state and
  no commands. What a program does with a level-input it does not accept, or
  with accepted inputs that carry a result past the bound on an integer, is
  outside this spec, and no trace shows either. An implementation may type them
  more narrowly than `Data`.
- A route is a string path: one or more segments, each a `/` followed by one or
  more of the characters `A-Z a-z 0-9 _ . -`. A binding may dress a route as a
  constructor, `Key("toggle")` for `Msg("/key", "toggle")`; a trace shows the
  string.
- `subscriptions` is the level-output whose audience is the runtime: what the
  program wants kept running. `view` is the one whose audience is the world. The
  loop treats them alike, as data it does not look inside.
- A `Cmd` asks an interpreter outside the program to act on `request`. Given a
  `reply` route, the outcome comes back later as `Msg(reply, outcome)`, a
  failure included. Request and response is nothing more than this pair. An
  interpreter is trusted, as an adapter is, to answer with a value the reply
  route accepts.

> [!TODO] The owner's ruling of 2026-12-04, sensatim: `init` does not guess. It
> is given the level-input, as `update` and the views are, so it can start from
> what the world is. `start` and the first `step` change with it.

> [!TODO] The owner's ruling of 2026-12-04, sensatim: a route is, today, the
> name of a kind of message, and nothing more. No program, trace or test has a
> route of two segments, so the segment grammar goes until machines are nested
> by declaration. A binding gives a program's author a checked type per kind of
> message, and the name as a string exists only on the wire. When nesting is
> built, a path is a sequence of such names, one per level, added by the wiring
> and not written by the author: a sequence, not one string with slashes.

> [!TODO] The owner's reading of 2026-12-04, sensatim: `subscriptions` defines
> where a program's messages come from. State the rule: every source of
> messages is named by an output of the program, a subscription for an outside
> source and a command's `reply` for an outcome. No adapter is wired that the
> program did not ask for, a key adapter included. Say what a subscription that
> re-reads the views asks for (`"frames"`), beside one whose source sends
> messages (`"keydown"`, or a tick every 20 ms on a named route), and that a
> subscription may carry parameters.

> [!TODO] The owner's rulings of 2026-12-04, sensatim, on the Python beside
> this spec: a program is a frozen dataclass that implements an interface a
> type checker checks; a part of a program that has state groups its functions
> the same way; and no bare `str` or `dict` stands where a checked type could.

## The loop

The loop is one deterministic function, `step`. It holds the program's state and
decides which arrival becomes which call of `update`. It reads no clock,
performs no command and draws nothing; [the pump](#the-pump) does those.

```python
class Dispatch:  # a message from outside: a key adapter, a subscription's source
    msg: Msg

class Reply:  # the outcome of the command that left with this tag
    tag: int
    value: Data

type Arrival = Dispatch | Reply | None  # None: only the level-input is new

class Sent:  # a command as it leaves the loop
    tag: int
    reply: str | None
    request: Data

class Output:
    edge_out: list[Sent]
    subscriptions: Data
    view: Data

class Loop[State]:
    state: State
    unsent: list[Cmd]  # init's commands, until the first step sends them
    next_tag: int  # how many commands have been sent
    pending: dict[int, str]  # tag -> reply route, per command still owed an outcome

def start(program: Program[State]) -> Loop[State]: ...
def step(program, loop, arrival: Arrival, level: Data) -> tuple[Loop[State], Output]: ...
```

`start(program)` is `Loop(state, unsent, next_tag=0, pending={})`, where
`state, unsent = program.init`. It calls nothing.

`step(program, loop, arrival, level)` does four things, in this order:

1. Resolve. The arrival becomes at most one message.
   - `None`: no message.
   - `Dispatch(msg)`: `msg`.
   - `Reply(tag, value)` where `tag` is a key of `pending`: the message
     `Msg(pending[tag], value)`, and `tag` is removed from `pending`.
   - `Reply(tag, value)` for any other `tag`: no message. The reply is dropped.
2. Update. Given a message, `state, cmds` is
   `program.update(loop.state, msg, level)`. Given none, `update` is not called:
   `state` is `loop.state` and `cmds` is empty.
3. Send. Each command of `loop.unsent + cmds`, in that order, takes the tag
   `next_tag`, and `next_tag` goes up by one. If its `reply` is not `None`,
   `pending[tag] = reply`. `edge_out` is these commands with their tags, in the
   same order. `unsent` becomes empty.
4. View. `subscriptions` is `program.subscriptions(state, level)` and `view` is
   `program.view(state, level)`, from step 2's `state` and this call's `level`.

> [!TODO] The owner's ruling of 2026-12-04, sensatim: "we should remove any
> types that can be removed, just generally, where it doesn't sacrifice
> clarity, typesafety." So `Dispatch` goes: a message from outside is the
> message itself. The loop's names and the trace's keys were renamed on the
> owner's walk of the same day. The single source is the Python:
> `python/tea/tea.py` for the shapes, `python/replay_test.py` for worked lines.

> [!TODO] Agent-authored 2026-12-04, vetoable: `None` is not an arrival, since
> nothing arrived. It is a sample: a reader of the level-outputs asking for
> them at the current level-input. Rename it here and in the pump.

It returns the new `Loop` and the `Output`. What follows from the order:

- Tags count every command sent, from 0, whether or not it wants a reply. A tag,
  in a reply as in a sent command, is an integer from 0 to `2**53 - 1`.
- A reply matches only a command that an earlier call sent. A second reply to
  one tag is dropped, and so is a reply to a command that wanted none.

### The loop as a `Machine`

The kernel's `Machine I O` is a state type, an initial state, and
`step : I → State → O × State`: one output per input, and no view. The loop is
the machine whose `I` is the pair of an arrival and a level-input, whose `O` is
`Output`, whose `State` is `Loop`, and whose initial state is `start(program)`.

- A program's edge-outputs are the `edge_out` list of the tick that sent them; a
  tick that sends none has the empty list.
- A program's level-outputs are fields of every tick's output, computed from the
  state after that tick and that tick's level-input. To read them without
  changing the state, run a tick whose arrival is `None`. A tick computes every
  level-output; how often each is reconciled is the pump's matter.
- `Machine` has no output before its first input, so `init`'s commands leave on
  the first tick, ahead of that tick's own.
- The edge-input is a sum (nothing, or one arrival) and the level-input a plain
  value, as in the ledger's EDGE_AS_OPTION.

The same four steps, read at three depths:

- Ports, the ledger's SHAPE, with any number of named view functions: the four
  steps without `Reply` and without tags. An arrival is a message or nothing,
  `edge_out` is the commands themselves, the state is `(state, unsent)`, and the
  output holds one level-output per view function.
- A TEA program: the ports machine whose step function is `update` and whose
  view functions are exactly `subscriptions` and `view`.
- The loop: that machine with step 1 in front, step 3's tags behind, and
  `next_tag` and `pending` added to the state.

### The pump

A pump is the impure caller of `step`. It owns one `Loop` value, a
first-in-first-out queue of arrivals, an interpreter for requests, and a
reconciler for each level-output. It begins by appending one `None`, which sends
`init`'s commands and puts the first level-outputs in place.

1. Whatever happens is appended to the queue: a `Dispatch` by an adapter, a
   `Reply` by an interpreter, a `None` by whatever wants the level-outputs
   recomputed, such as a frame callback. Appending never calls `step`.
2. The pump takes arrivals from the head of the queue, one at a time. For each
   it samples the level-input once, calls `step`, and keeps the new `Loop`.
3. It then performs that call's `edge_out`, in order, each at most once. An
   interpreter receives the `request` and a function that appends
   `Reply(tag, outcome)`. An interpreter that answers at once has still only
   appended.
4. Between calls of `step`, never during one, it reconciles each level-output:
   it compares the latest value with what is in place, by the equality above,
   and applies the difference. It may skip values. Once the queue is empty, the
   latest value of each is in place.

Rules 3 and 4 both follow a call, in either order. The queue is the pump's and
is not part of `Loop`: `step` is called in queue order, so the order of a
trace's lines is the queue.

### The ledger's runtime rules

- `step` keeps ATOMIC_LEVEL_INPUT (a call has one `level`, which `update` and
  both views see and the trace records), the order of EDGE_OUTPUT_ORDER (step
  3), CONVERGE (step 4), and LATE_REPLY in the one case that exists without a
  stop or a restart (step 1's drop).
- The pump keeps SERIAL (rule 2), NESTED_REPLY (rules 1 and 3: a reply made
  during a call is an arrival at the tail, and a later line of the trace), the
  "at most once" of EDGE_OUTPUT_ORDER (rule 3), and CONVERGE's licence to skip
  (rule 4).
- Absent, because this spec has no stop, restart or cancellation: NO_REPLAY,
  CANCEL_FATE, LATE_REPLY's other cases, and FAIL_POLICY. A program's functions
  are total, and the spec says nothing of one that throws.
- [The canvas][canvas] sends no command, so its traces never exercise
  EDGE_OUTPUT_ORDER, NESTED_REPLY or LATE_REPLY: every `edge_out` is empty and
  no arrival is a `Reply`. [The asker][ask] exists to exercise them.

## The trace format

A trace is a UTF-8 text file of JSON lines, at `spec/<program>/traces/*.jsonl`.
Each line is one JSON object, the record of one call of `step`, in call order,
and each line ends with a newline. There are no blank lines, and there is at
least one line.

| Key         | Value                                                                           |
| ----------- | ------------------------------------------------------------------------------- |
| `edge_in`   | `null`, or `{"dispatch": {"route", "value"}}`, or `{"reply": {"tag", "value"}}` |
| `level_in`  | the level-input                                                                 |
| `edge_out`  | a list of `{"tag", "reply", "request"}`                                         |
| `level_out` | `{"subscriptions", "view"}`                                                     |

- `edge_in` and `level_in` are what the call was given; `edge_out` and
  `level_out` are what it returned. A level-output is recorded as its value, not
  as a hash.
- A trace begins at `start(program)` and records no state.
- A number is written as an optional `-` and digits, with no fraction and no
  exponent. JSON Schema's `integer` would admit `1.0`; a trace does not.

[`trace.schema.json`][schema] describes one line. To check the form of trace
files against it and against the rules above:

    uv run spec/validate-trace.py spec/*/traces/*.jsonl

## Replaying a trace

An implementation replays a trace exactly when this procedure passes:

1. `loop = start(program)`, for the program the trace's directory names.
2. For each line, in order, numbered from 1: parse it into a record `r`, and
   call `loop, out = step(program, loop, r.edge_in, r.level_in)`. Then compare,
   by the equality of [Data](#data), in this order: `out.edge_out`, each `Sent`
   as its `{"tag", "reply", "request"}`, with `r.edge_out`, `out.subscriptions`
   with `r.level_out.subscriptions`, and `out.view` with `r.level_out.view`.
3. At the first pair that is not equal, fail. Report the line number, which of
   the three differed, and both values. Go no further: after a divergence the
   `Loop` means nothing.
4. Pass when every line has been compared.

What a harness holds to:

- The `step` under test is the one the binding's pump calls, with the binding's
  own program, and not a copy written for the harness.
- The harness supplies nothing the trace does not. It has no clock, no
  interpreter and no reconciler; a command in `edge_out` is compared and never
  performed.
- Equality is the one defined under Data, which is not the host's. In Python
  `True == 1` and `1 == 1.0`; in TypeScript `===` on two objects asks whether
  they are one object.

An implementation conforms when it replays every trace under `spec/*/traces/`
exactly. The first failing line is where it diverges: the kernel proves that a
machine's first `k` outputs depend only on its first `k` inputs (`run_causal`).

[machine]: ../docs/dev/mealy-kernel/Mealy/Machine.lean
[ledger]: ../docs/dev/claims.kb/generalized-mvc.md
[canvas]: canvas/README.md
[ask]: ask/README.md
[schema]: trace.schema.json
