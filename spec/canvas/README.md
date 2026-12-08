# The pausable shader canvas

A [program][program], [`python/canvas.py`][py], for a page that draws a fragment
shader and takes four actions from the keyboard. It reads the time at each
key-down, and at each frame while it runs. All of its times are whole
milliseconds.

Only the clock and the help hold state, so of its parts only they are machines.
The keymap is a function and the shader's uniforms a dataclass. The canvas puts
the clock and the help side by side, a `MachinePair`, behind its keymap: a
[`Parent`][composition] of the pair.

## The keymap

`keymap(bindings, key)` gives the action of the first binding for `key`, or
nothing. The canvas's bindings, `BINDINGS`:

| Key   | Action     | Description            |
| ----- | ---------- | ---------------------- |
| `" "` | `"toggle"` | `pause or run`         |
| `"r"` | `"resume"` | `run`                  |
| `"."` | `"step"`   | `one frame on, paused` |
| `"?"` | `"help"`   | `this help`            |

## The clock

`Clock(step_ms)` is the only part that knows about pausing. Its state is
`Paused(shows)` or `Running(origin, shows)`: `shows` is the time it reads, and
`origin` the world's time at which it read zero. `init` is `Paused(0)`. Its view
is `shows`. It holds `Sampled(Time, at=Frame)` while it runs, and nothing while
paused.

Its messages are a `Sample` of the time taken at an action or at a frame. Each
cell is the next state; any other message changes nothing.

| Message                       | `Running(origin, shows)`         | `Paused(shows)`               |
| ----------------------------- | -------------------------------- | ----------------------------- |
| `Sample(Time(now), "toggle")` | `Paused(now - origin)`           | `Running(now - shows, shows)` |
| `Sample(Time(now), "resume")` | unchanged                        | `Running(now - shows, shows)` |
| `Sample(Time(now), "step")`   | `Paused(now - origin + step_ms)` | `Paused(shows + step_ms)`     |
| `Sample(Time(now), Frame())`  | `Running(origin, now - origin)`  | unchanged                     |

## The help

`Help(bindings)` is `"closed"` or `"open"`, and `init` is `"closed"`. The action
`"help"` opens it if closed and closes it if open; any other action changes
nothing. It holds nothing. Its view, while open, is one line per binding, the
key (`Space` for `" "`) and its description; while closed, `None`.

## The canvas

`Canvas(clock, help, bindings)` is a `Parent` whose parts are
`MachinePair(clock, help)`: its state is theirs, `(clock, help)`, and `init` is
theirs. The clock's place is 0, `CLOCK`, and the help's 1, `HELP`. It holds
`Sampled(Time, at=KeyDown)`, then what its parts hold: while the clock runs,
`InPlace(0, Sampled(Time, at=Frame))`.

- Given the time at a key-down, it looks the key up in its own `bindings`. A
  key with no action changes nothing. An action goes, with the time, to the
  clock as `Placed(0, Sample(time, action))`, and alone to the help as
  `Placed(1, action)`.
- Given any other message, the time at a frame in the clock's place,
  `Placed(0, Sample(time, Frame()))`, it hands it to its parts.

Its view is `View(ShaderUniforms(time), help)`: the time its clock reads, and
the help's lines, each taken from its place, as neither names an input.
`CANVAS` is the canvas of a clock monitored as `clock` with `step_ms` 16, a help
of `BINDINGS`, and `BINDINGS`.

## Its traces

Each is the records of the monitor `canvas` of its run while a host with no
performers but its test world's runs it through a script of [`python/traces.py`][traces]:

- [`traces/run-pause-step.jsonl`][run-pause-step], `RUN_PAUSE_STEP`: it runs,
  pauses, steps one frame on while paused, and runs again. The shader's times
  drawn are 0, 16, 32, 40, 56 and 72.
- [`traces/key-and-frame-together.jsonl`][together], `KEY_AND_FRAME_TOGETHER`:
  key-downs and frames given together, at each of its moments.

[program]: ../README.md#a-program
[composition]: ../README.md#composition
[py]: ../../python/canvas.py
[traces]: ../../python/traces.py
[run-pause-step]: traces/run-pause-step.jsonl
[together]: traces/key-and-frame-together.jsonl
