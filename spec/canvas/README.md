# The pausable shader canvas

A [program](../README.md#a-program) for a page that draws a fragment shader and
takes four commands from the keyboard. They are the commands that `keys.ts` of
`my-own-shadertoy` already turns a key-down into, before it stops at a
`run(command)` with no body.

> [!TODO] The owner's ruling of 2026-12-04, sensatim: restate this page as
> [`python/canvas.py`][py] now has it. The keymap is inside the program, which
> takes a raw key-down and makes the command itself. Pausing is confined to a
> clock part, and the part that feeds the shader is handed a time. The help
> lines come out of `view`, computed from the keybinds as data. The traces, the
> Lean and the TypeScript follow.

## Ports

| Port            | Kind         | Values                                                  |
| --------------- | ------------ | ------------------------------------------------------- |
| `/key`          | edge-input   | `"toggle"`, `"resume"`, `"step"`, `"help"`              |
| the clock       | level-input  | `{"now": n}`: `n` is whole milliseconds on any clock    |
| `subscriptions` | level-output | `["frames"]` while running, `[]` while paused           |
| `view`          | level-output | `{"time": t, "help": h}`: the uniforms the shader draws |

The program accepts `Msg("/key", command)` for those four commands and
`{"now": n}` for any integer `n`, and nothing else. It has no edge-output: every
`update` returns the empty list of commands. `time` is the shader's time in
whole milliseconds, so no float is in the program or in a trace.

## State

| Field    | Type          | Meaning                                                               |
| -------- | ------------- | --------------------------------------------------------------------- |
| `origin` | `int`         | the clock reading at which the shader's time is zero                  |
| `frozen` | `int \| None` | `None` while running; while paused, the clock reading the frame shows |
| `help`   | `bool`        | whether the help overlay is open                                      |

`init` is `(State(origin=0, frozen=0, help=False), [])`: paused, at time zero.
`init` cannot read the clock, so the first `resume` or `toggle` sets `origin`.

## `update`

`now` is `level["now"]`, and `STEP_MS` is 16, one frame at about 60 Hz. Each
cell gives the fields that change; the rest keep their values.

| Command    | Running (`frozen is None`) | Paused                                                 |
| ---------- | -------------------------- | ------------------------------------------------------ |
| `"toggle"` | `frozen = now`             | `origin = origin + now - frozen`, then `frozen = None` |
| `"resume"` | nothing                    | `origin = origin + now - frozen`, then `frozen = None` |
| `"step"`   | `frozen = now + STEP_MS`   | `frozen = frozen + STEP_MS`                            |
| `"help"`   | `help = not help`          | `help = not help`                                      |

Resuming moves `origin` forward by the length of the pause, so the shader's time
continues from where it stopped. `step` leaves the canvas paused, one frame on.
`update` reads `now` in the same call as the key, because the clock is a
level-input and not a request.

## The views

| View                          | Running                                | Paused                                    |
| ----------------------------- | -------------------------------------- | ----------------------------------------- |
| `subscriptions(state, level)` | `["frames"]`                           | `[]`                                      |
| `view(state, level)`          | `{"time": now - origin, "help": help}` | `{"time": frozen - origin, "help": help}` |

## The pump for this program

On a page, [the pump](../README.md#the-pump) has four parts:

- The key adapter is `keys.ts` with `run(command)` filled in: it appends
  `Dispatch(Msg("/key", command))`. It still drops `noop` itself.
- The level-input is `{"now": floor(performance.now())}`, rounded here, before
  the value enters the program.
- The reconciler for `subscriptions` starts a `requestAnimationFrame` loop when
  `"frames"` appears and cancels it when `"frames"` goes. Each frame callback
  appends `None`.
- The reconciler for `view` acts when the value differs from the one last drawn:
  it writes the uniforms, with `time / 1000` as the shader's seconds, and draws
  one frame. That division is the only float, and it comes after everything a
  trace records.

So a key-down reaches a drawn frame in one pass: the adapter appends, the pump
calls `step`, `update` runs with the clock's reading, and the two reconcilers
receive the new level-outputs. While running, each frame is a `None` arrival
whose `view` has a later `time`. While paused, no frame callback runs, and a
`step` or `help` key still draws exactly one frame, because it changed `view`.

## A trace, worked by hand

[`traces/hand-written.jsonl`][trace] was written by hand from the tables above,
not exported from the Lean loop. Every line has `edge_out` `[]`. The state
columns show the state after the line's `update`, `S` is `subscriptions`, and
`view.help` equals the `help` column.

| Line | Arrival  | `now` | `origin` | `frozen` | `help` | `S`          | `view.time` | Why                               |
| ---- | -------- | ----- | -------- | -------- | ------ | ------------ | ----------- | --------------------------------- |
| 1    | `None`   | 5000  | 0        | 0        | False  | `[]`         | 0           | the initial state: 0 - 0          |
| 2    | `resume` | 5000  | 5000     | None     | False  | `["frames"]` | 0           | origin = 0 + 5000 - 0             |
| 3    | `None`   | 5016  | 5000     | None     | False  | `["frames"]` | 16          | a frame: 5016 - 5000              |
| 4    | `None`   | 5033  | 5000     | None     | False  | `["frames"]` | 33          | a frame: 5033 - 5000              |
| 5    | `toggle` | 5040  | 5000     | 5040     | False  | `[]`         | 40          | paused: 5040 - 5000               |
| 6    | `None`   | 9000  | 5000     | 5040     | False  | `[]`         | 40          | the clock moved, the time did not |
| 7    | `step`   | 9100  | 5000     | 5056     | False  | `[]`         | 56          | frozen = 5040 + 16                |
| 8    | `help`   | 9200  | 5000     | 5056     | True   | `[]`         | 56          | help opens while paused           |
| 9    | `toggle` | 10000 | 9944     | None     | True   | `["frames"]` | 56          | origin = 5000 + 10000 - 5056      |
| 10   | `None`   | 10016 | 9944     | None     | True   | `["frames"]` | 72          | a frame: 10016 - 9944             |
| 11   | `resume` | 10020 | 9944     | None     | True   | `["frames"]` | 76          | already running: nothing changes  |
| 12   | `step`   | 10030 | 9944     | 10046    | True   | `[]`         | 102         | frozen = 10030 + 16, less 9944    |
| 13   | `help`   | 10040 | 9944     | 10046    | False  | `[]`         | 102         | help closes                       |

[py]: ../../python/canvas.py
[trace]: traces/hand-written.jsonl
