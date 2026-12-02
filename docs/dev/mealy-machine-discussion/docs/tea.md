# The `Tea` library

`Tea` builds [the spec][spec]'s programs on the kernel's `Machine` record. Its
types are each program's own (keys, integers, records); a wire per program meets
the spec's `Data`. `lake build` builds it. The executable `TeaTrace` replays the
spec's trace files through the loop and writes the generated ones.

## Definitions

`Tea/Ports.lean`:

- `Ports`: the first of the three depths in "The loop as a `Machine`": a state,
  `init`'s state and commands, a step function reading a message and the
  level-input, and every level-output as one value.
- `Ports.toMachine`: the four steps of "The loop" without `Reply` and tags: the
  edge-input is a message or nothing, the state is the program's state with
  `init`'s unsent commands, which leave on the first tick ahead of its own.

`Tea/Program.lean`:

- `Cmd`: the `Cmd` class of "A program": a request and an optional reply route.
- `Program`: the `Program` class of "A program", plus `onReply`, which turns an
  outcome on a reply route into a message (that section's
  `Msg(reply, outcome)`). TEA proper is the case whose level-input is `Unit`.
- `Program.toPorts`: the second depth, "A TEA program": the ports machine whose
  step function is `update` and whose level-outputs are `subscriptions` and
  `view`.
- `Program.toMachine`: that ports machine as a `Machine`.

`Tea/Loop.lean`, "The loop" and "The loop as a `Machine`":

- `Arrival`: `Dispatch` and `Reply`, a reply's tag a `Nat`; the spec's `None` is
  the `none` of `Option Arrival`.
- `Sent`: a command as it leaves the loop: its tag, reply route and request.
- `Output`: `edge_out` (`edgeOut`), `subscriptions` and `view`.
- `Loop`: the program's state, `unsent`, `next_tag` (`nextTag`) and `pending`, a
  list of tag and route in the order sent.
- `Loop.start`: `start(program)`.
- `Loop.step`: `step(program, loop, arrival, level)`, written as its four steps,
  resolve, update, send and view.
- `Loop.machine`: the loop as a `Machine` whose input is an arrival or nothing
  beside the level-input, whose output is `Output`, and whose initial state is
  `Loop.start`.
- `Loop.states`: the `Loop` after each tick of a run, which the outputs do not
  show.

`Tea/LoopLaws.lean`, laws of the loop for every program:

- `Loop.WellTagged`: every pending tag is below `next_tag`, and no tag is
  pending twice.
- `Loop.resolve`: step 1 as a pure function of the arrival, the level-input and
  the register `(next_tag, pending)`.
- `Loop.send`: step 3 as a pure function of the program's commands and
  level-outputs and the register.
- `Loop.around`: the loop rebuilt from the kernel's combinators around any
  program machine: `resolve`, then the machine beside the register, then `send`,
  in a `loopD` whose register is `(next_tag, pending)`.

`Tea/Data.lean`, "Data":

- `Data.Raw`: a JSON value with no float, an object's entries in any order.
- `Data.Raw.Normal`: every object's keys strictly increase, so they are sorted
  and unique.
- `Data`: a normal `Raw` value, so two data the spec calls equal are equal in
  Lean. `Data.obj` sorts its entries by key, a later entry replacing an earlier
  one with the same key.
- `Data.head`: a datum's top level, its parts again `Data`: what a decoder
  matches on.
- `Data.toJson`: JSON text, keys sorted; it fails on an integer past
  `2**53 - 1`.

`Tea/Wire.lean`, where a typed program meets "A program"'s `Data` and string
routes:

- `Wire`: decoders for a message (from a route and a value), the level-input and
  a reply's outcome, and encoders for a request, a reply route, `subscriptions`
  and `view`. Its law `decodeMsg_reply`: a reply, decoded as a message on its
  route, is `onReply` of its decoded outcome.
- `Wire.program`: the typed program with every type `Data`. A message or
  level-input it does not accept leaves the state and sends nothing; given a
  level-input it does not accept, both level-outputs are `null`.
- `EdgeIn`: an arrival as a trace writes it, a reply's tag any integer.
  `EdgeIn.arrival` makes a reply with a negative tag no arrival: it is dropped.
- `Wire.start`, `Wire.step`: the loop over `Data`: `Loop.start` and `Loop.step`
  of `Wire.program`.
- `Canvas.wire`, `Ask.wire`: each program's wire, beside it.

`Tea/Trace.lean`, "The trace format" and "Replaying a trace":

- `Trace.Line`: one line: `edge_in`, `level_in`, `edge_out`, and the two
  level-outputs. `Line.ofData` reads one; `Line.toJson` writes one, its four
  keys in the order of the spec's table.
- `Trace.Divergence`: the spec's report: the line, which of the three values
  differed, and both.
- `Wire.record`: one call of the loop over `Data`, as a line.
- `Wire.replay`: the spec's replay procedure, from `start`: the first
  divergence, or none.
- `Wire.generate`: a run from `start` whose inputs a generator chooses beside
  the loop, seeing its state. An input is drawn again if its line or the loop's
  state would pass the spec's integer bound.

`Tea/TraceGen.lean`: `Canvas.files` and `Ask.files`, each generated trace by
name, from a fixed seed (see "The traces" below).

`TeaTrace.lean`, the executable, the only file that imports core's
`Lean.Data.Json`: `replay` reads trace files and replays them, `generate` writes
the generated traces, `test` does both checks of `lake test`.

`Tea/Canvas.lean`, the program of [the canvas][canvas]:

- `Key`: the four values of its `/key` port.
- `Subscription`: the one value, `frames`, its `subscriptions` list can hold.
- `State`: its State table: `origin`, `frozen`, `help`.
- `View`: its `view` port: `time` and `help`.
- `stepMs`: `STEP_MS`, 16 milliseconds.
- `update`: its `update` table.
- `program`: the whole program, with `init`, its views table, and no commands.

`Tea/Ask.lean`, the program of [the asker][ask]:

- `Msg`: its two edge-inputs, `/ask` and `/answer`.
- `Req`: its three requests: a doubling, a log note, and `"hello"`.
- `Route`: its one reply route, `/answer`.
- `View`: its `view` port, `total`.
- `program`: the whole program, with `init`, its `update` table, and replies on
  `/answer` delivered as `/answer` messages.

## Theorems and checked examples

- `Ports.toMachine_step_none`: once `init`'s commands are sent, a tick with no
  message changes nothing and sends nothing; it only reads the level-outputs.
- `Tea/Canvas.lean`'s example: the canvas, run on the thirteen lines of its
  hand-written trace, gives that trace's subscriptions, shader time and help on
  every line, and sends no command.
- `Tea/Ask.lean`'s example: the asker, given two asks and then the reply to the
  second, sends `"hello"` first, then each ask's doubling and log note in order,
  and its total becomes 14.
- `Tea/Canvas.lean`'s second example: `Loop.machine` of the canvas, run on the
  thirteen lines, gives every line's subscriptions, shader time and help with
  `edge_out` empty, and `Loop.states` gives every line's `origin`, `frozen` and
  `help`.
- `Tea/Ask.lean`'s second example: `Loop.machine` of the asker, run on the eight
  arrivals of its hand-written table, gives every line's sent commands (tag,
  reply route, request) and total, and `Loop.states` gives every line's pending
  tags.

`Tea/LoopLaws.lean`, all in namespace `Tea.Loop`, for every program, loop and
input:

- `step_edgeOut`: a step sends `unsent`, then its own commands, tagged from
  `next_tag`.
- `step_tags`: a step's commands take the tags `next_tag`, `next_tag + 1`, and
  so on, in order.
- `step_nextTag`: `next_tag` rises by the number of commands a step sends.
- `tags_sublist_of_filterMap_reply`: the tags a list of sent commands adds to
  `pending` are some of its tags, in order.
- `step_pending`: a step's `pending` is part of the old one, followed by entries
  whose tags are some of the step's own tags.
- `step_reply_unowed`: a reply whose tag is not pending is exactly a tick with
  no arrival.
- `step_none_state`: a tick with no arrival calls no `update` and leaves the
  program's state as it was.
- `step_none_sent`: a tick with no arrival sends `unsent`'s commands and no
  others.
- `step_reply_owed`: a reply whose tag is pending is exactly the dispatch of
  `onReply` of the tag's route and the reply's value, to the loop with that tag
  removed from `pending`.
- `step_settled`: a tag below `next_tag` and not pending stays so after any
  tick.
- `step_reply_owed_settles`: after an owed reply, its tag is no longer pending.
- `runFrom_tags`: over a run from any loop, the tags sent are `next_tag`,
  `next_tag + 1`, and so on.
- `run_tags`: over a run from `start`, the tags sent are 0, 1, 2, and so on,
  with no gap or repeat.
- `WellTagged.lt_of_lookup`: in a well-tagged loop, a pending tag is below
  `next_tag`.
- `wellTagged_start`: `start` is well tagged.
- `step_wellTagged`: a step keeps a loop well tagged.
- `states_wellTagged`: every loop reached from `start` is well tagged.
- `step_none_idle`: once nothing is unsent, a tick with no arrival returns the
  loop unchanged and sends nothing.
- `runFrom_eraseIdx_none`, `run_eraseIdx_none`: removing such a tick from a run
  removes its line of the trace and changes no other. From `start`, this needs
  the tick not to be the first, or `init` to send nothing.
- `machine_traceEq_around`: the loop is `≈` `around` of its program's `onReply`
  and machine.
- `around_congr`: `around` of `≈` machines is `≈`.
- `machine_congr`: two programs whose machines are `≈` and whose `onReply` are
  equal have loops with equal outputs on every input list.

`Tea/Data.lean`:

- `Data.Raw.insertEntry_sorted`, `Data.Raw.insertEntries_sorted`: inserting
  entries keeps an object's keys strictly increasing.
- Its `example`: two objects with the same entries in another order, one key
  given twice, are equal, by `decide`. Its `#guard`s: the printer sorts keys and
  escapes strings, prints `2**53 - 1`, and refuses `2**53` and `-2**53`.

## The traces

`lake test`, run from this directory, builds `MealyTest` (the kernel's law
tests), then runs `TeaTrace test ../../../spec`, which fails unless both hold:

- every generated trace under `/spec/*/traces/` is exactly what the generator
  writes now;
- every trace there, `hand-written.jsonl` included, replays through the Lean
  loop over `Data`, by the spec's procedure.

To regenerate after changing the loop, a program or `Tea/TraceGen.lean`:
`lake exe TeaTrace generate ../../../spec`. To replay files:
`lake exe TeaTrace replay PATH...`; a file's program is its directory's name.

The generated traces, each named for what it aims at:

- `canvas/traces/clock-jumps-and-runs-backwards.jsonl`: readings that jump
  millions of milliseconds forward, run backwards, or stand still, so `time`
  goes negative and `origin` moves either way.
- `canvas/traces/readings-negative-and-near-the-bound.jsonl`: readings within
  100 of `2**53 - 1` or of its negative, small negative ones and zero, so
  `time`, `origin` and `frozen` come near the spec's bound without passing it.
- `canvas/traces/long-runs-of-one-key.jsonl`: four to nine presses of one key in
  a row: repeated `toggle`, `step` while paused, `resume` while running, `help`.
- `canvas/traces/every-key-in-every-state.jsonl`: each of the four keys pressed
  in each of the four states (running or paused, help open or closed).
- `ask/traces/replies-out-of-order.jsonl`: owed replies, mostly to a pending tag
  other than the oldest, with ticks of no arrival between.
- `ask/traces/replies-nobody-is-owed.jsonl`: second replies, replies to a
  command that wanted none (`"hello"`, a note), replies to tags not yet sent,
  among owed ones.
- `ask/traces/dispatches-on-the-reply-route.jsonl`: messages dispatched on
  `/answer` from outside, among asks and owed replies.
- `ask/traces/many-commands-tags-past-100.jsonl`: enough asks that tags pass
  100, with some replies.

## What the traces cannot see

Replaying a trace checks a loop's outputs line by line: the commands it sent and
its two level-outputs. Two things escape that check.

- What never reaches an output. A loop that delivered a reply nobody is owed, on
  a route the program then ignores, would print the same lines as a correct
  loop: the program's state changes, and no output shows it. The proofs above
  say directly when `update` is called: for a reply, exactly when its tag is
  pending, with that route's message, and at most once (`step_reply_unowed`,
  `step_reply_owed`, `step_settled`). They also fix `Loop`'s fields, which no
  trace records: tags are fresh and in order, and `pending` holds each at most
  once (`run_tags`, `states_wellTagged`).
- Every other input. A trace is one input sequence; the proofs cover all of
  them, and every program, where the traces cover a few.

[spec]: ../../../../spec/README.md
[canvas]: ../../../../spec/canvas/README.md
[ask]: ../../../../spec/ask/README.md
