# The `Tea` library

`Tea` builds [the spec][spec]'s programs on the kernel's `Machine` record. Its
types are each program's own (keys, integers, records), not the spec's `Data`.
`lake build` builds it.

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

[spec]: ../../../../spec/README.md
[canvas]: ../../../../spec/canvas/README.md
[ask]: ../../../../spec/ask/README.md
