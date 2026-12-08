> [!NOTE] This page imports the old `src/`, now removed; `pnpm check` leaves it out until stage 3 of `../.claude/port.md` rewrites it.

# Your `run(command)`, filled in

This page runs [the pausable canvas][canvas] in a browser. It is written for
the author of `my-own-shadertoy`, starting from the `run(command)` in
`apps/bukzor-shadertoy/src/pages/canvas/keys.ts`, which has no body.

    cd typescript && pnpm install
    pnpm page          # serves this page and opens /page/ (Chrome: WebGPU)
    pnpm page:check    # drives it in headless Chromium, see below

Space runs and pauses, `.` steps one frame while paused, `r` runs, and `?`
opens the help. The page starts paused at time zero.

## One key-down, start to finish

1. `keys.ts` is your file, with `run(command)` given a body:
   `dispatch(key(command))`. `key("toggle")` is the message
   `{ route: "/key", value: "toggle" }`. `dispatch` is the pump's, handed in by
   `main.ts` through `keyHandler(app.dispatch)`. The handler keeps your
   `isEditable` check, your `noop`, and your `preventDefault`.
2. `dispatch` only appends the message to the pump's queue. The pump runs its
   queue in a microtask, so after your handler returns and before the browser
   paints.
3. The pump reads the clock once, `Math.floor(performance.now())`, and calls
   the program's `update(state, msg, { now })`. That is [`canvas.ts`][program],
   a plain function from one state to the next.
4. The pump computes two values from the new state. `subscriptions` is
   `["frames"]` while running and `[]` while paused. `view` is
   `{ time, help }`. Each goes to its reconciler, and only when it has changed:
   - [`frames.ts`][frames] starts a `requestAnimationFrame` loop when
     `"frames"` appears and cancels it when `"frames"` goes. Each frame calls
     `app.refresh()`, which re-reads the clock and recomputes `view`.
   - The `view` reconciler in [`main.ts`][main] writes `time / 1000` to the
     shader's uniform, draws one frame ([`draw.ts`][draw]), and shows or hides
     the help.

While paused, no animation frame is requested at all. A step or a help key
draws exactly one frame, because it changed `view`.

## What each part of your app becomes

| In `my-own-shadertoy`                                       | Here                                                                                       |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `keys.ts`: `run(command)` with no body                      | `dispatch(key(command))`, with `dispatch` passed in ([`keys.ts`][keys])                    |
| `keys.ts`: `type Command`                                   | the program's `Key`, plus your `noop`, which never leaves `keys.ts`                        |
| `main.ts`: `addEventListener("keydown", onKeyboardEvent)`   | the same call, with `keyHandler(app.dispatch)`                                             |
| `main.ts`: `webGpuDemo()`, one clear, once                  | `shader(canvas)`: set up once, then `draw(seconds)` for each changed view                  |
| `app.ts`: `State`, `update(s, c)`, `view(s, …)`, `initial`  | `canvas.ts`: `State`, `update(state, msg, level)`, `view(state, level)`, `init`            |
| milestone 0.3: the frame loop that pauses and single-steps  | `frames.ts` (20 lines), and the program's table of four keys                               |
| milestone 0.4: `update` reads no clock, testable in node    | it holds already: [the replay harness][harness] runs `canvas.ts` with no browser           |

The program settles three of milestone 0.3's questions, each in one line of
`canvas.ts`, and you can change any of them:

- A step advances by a fixed 16 ms.
- A pause does not jump: resuming moves `origin` on by the pause's length.
- While paused, no animation frames are requested.

Milestone 0.4's sketch differs on one point, the clock. In the sketch, the
clock's tick is a message. Here the clock is a *level-input*: a value read once
per call of `update` and passed beside the message, so a key and the time it
was pressed arrive together. A frame callback is not a message either.
`refresh()` only asks the pump to recompute `view` at the new time.

## What does not carry over

- **No floats in a program.** Every value that crosses the program's edge is
  JSON without fractions, so that the TypeScript, Python and Lean versions
  agree exactly. Your `app.ts` has `Zoom` with `factor: 1.25`. Here that must be
  a whole number: for example a zoom level `n`, with the factor `1.25 ** n`
  computed in the shader or the reconciler, as `time / 1000` is here.
- **Your `app.ts` commands carry values** (`Pan` with `dx`, `dy`). The canvas's
  keys are bare strings, so this example never met a message with a payload.
  Such a message works the same way: `{ route: "/pan", value: { dx: -10, dy: 0 } }`.
- **A frame number.** Milestone 0.3 wants a frame number that a step advances
  by one. The program here counts time, not frames. The "frame N" on the page
  counts draws, outside the program. To count frames, add a field to `State`
  and one line to each of `update` and `view`.
- **The help text** comes from the keymap, outside the program. `view` says
  only whether help is open. Your `view(s, bindings)` takes the bindings as an
  argument; here they are constants.
- **Your GPU packages.** `draw.ts` calls `requestAdapter` and `configure`
  itself, because this repo cannot import `@repo/gpu-device` or
  `@repo/gpu-canvas-surface`. In your app, their `requestDevice` and
  `getCanvasContext` replace the setup at the top of `shader()`.
- **Things this example never met:** canvas resize and `devicePixelRatio`
  (the size uniform is written once), a lost device, and key repeat. Holding
  `.` steps repeatedly, as your handler would.
- **Errors.** If `update` or a reconciler throws, the pump stops, and the error
  is rethrown from its microtask. That makes it an uncaught error, which your
  `showUncaughtErrors()` would display. The page here leaves it in the console.

## What is left for you to do

1. Copy `src/data.ts`, `program.ts`, `loop.ts`, `pump.ts` and `canvas.ts` into
   your app, about 320 lines, or into a package of their own. Milestone 0.4
   declines a generic app abstraction until a third use. The pump is such an
   abstraction. Its warrant here is the spec and its two example programs, not
   three uses in your app.
2. In `keys.ts`, give `run` a `dispatch` as [`keys.ts`][keys] does here, and
   map your keys to the four commands.
3. In `main.ts`, set up the device with your packages, build the pump with
   `level`, `subscriptions: animationFrames(() => app.refresh())` and a `view`
   reconciler that draws, and hand `app.dispatch` to the key handler.
4. Decide where `app.ts`'s pan and zoom go. One program can hold them beside
   the canvas's fields, with whole-number values, and its `view` grows to
   carry them to the shader.

## The headless check

`pnpm page:check` ([`page.check.ts`][check]) serves the page with Vite, opens
it in Playwright's Chromium with WebGPU on SwiftShader, and presses keys. It
asserts the following, with no console errors:

- One frame is drawn at load, and none after, with no animation frame
  requested.
- Space starts frames.
- Space again stops them: no draw, and no animation frame requested.
- `.` draws exactly one frame, 16 ms on, and changes the canvas's pixels.
- `?` opens the help and draws one frame.

It needs Playwright's Chromium (`pnpm exec playwright-core install chromium`).

[canvas]: ../../spec/canvas/README.md
[program]: ../src/canvas.ts
[frames]: frames.ts
[main]: main.ts
[draw]: draw.ts
[keys]: keys.ts
[harness]: ../src/replay.ts
[check]: page.check.ts
