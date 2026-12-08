# Your `run(command)`, filled in

This page runs [the pausable canvas][spec-canvas] in a browser. It is written
for the author of `my-own-shadertoy`, starting from the `run(command)` in
`apps/bukzor-shadertoy/src/pages/canvas/keys.ts`, which has no body.

    cd typescript && pnpm install
    pnpm page          # serves this page and opens /page/ (Chrome: WebGPU)
    pnpm page:check    # drives it in headless Chromium, see below

Space runs and pauses, `r` runs, `.` steps one frame while paused, and `?`
opens the help. The page starts paused at time zero.

The page is [`main.ts`][main], 30 lines: a `Host` of the canvas's run, handed
`NOBODY`, as the canvas causes nothing, and the browser's world, four modules
of [`browsing.ts`][browsing]. The program is [`canvas.ts`][program]; the
shader is [`draw.ts`][draw].

## Your `keys.ts` beside ours

Each part of your file, and where it went. The keymap and the help lines went
into the program; the editable check and `preventDefault` went into the
browser's world, which reads which keys have a command from the program's own
bindings.

| Your `keys.ts`                                                      | Here                                                                                                   |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| `type Command = "toggle" \| "resume" \| "step" \| "help" \| "noop"` | `Action` in [`canvas.ts`][program], without `"noop"`: `keymap` returns `null` for a key with no action |
| `const keymap: ReadonlyMap<string, {command, description}>`         | `BINDINGS`, a list of `Binding(key, action, description)`, in `canvas.ts`                              |
| `Binding<C>`, `lookup(bindings, key)`                               | `Binding` and `keymap(bindings, key)`, the same: the first binding for the key                         |
| `helpLines(bindings)`                                               | `Help.view`: one line per binding while open, `Space` for `" "`                                        |
| `resolveKeyInput(keyInput)`                                         | `keymap(BINDINGS, at.key)`, in `CANVAS`'s `handed`                                                     |
| `run(command)`, with no body                                        | the rest of `handed`: the action, with the time, to the clock; the action alone to the help            |
| `if (isEditable(event.target)) return;`                             | the same, in `keyDowns` ([`browsing.ts`][browsing]); `isEditable` is yours, word for word              |
| `if (command === "noop") return;`                                   | gone: every other key-down is given, and the canvas, finding no action, changes nothing                |
| `event.preventDefault()`                                            | in `keyDowns`, for a key that has a command, before the program runs                                   |
| `KeyInput`: `key`, `repeat`, `ctrlKey`, `metaKey`, `altKey`         | `KeyDown(key)`, [`browser.ts`][events]: `key` alone. A chord is left to the browser (below)            |

Your `main.ts`'s `window.addEventListener("keydown", onKeyboardEvent)` is
`browsing.keyDowns(window, hasCommand)`: it adds its listener when the program
first holds `KeyDown`, and removes it once the program holds it no more. The
page hands it `(key) => keymap(BINDINGS, key) !== null`.

A key-down pressed with Ctrl, Meta or Alt is a chord, and is not the page's:
`keyDowns` neither gives it nor prevents its default (`isChord`), so Ctrl+R
reloads with `r` bound. Shift is part of the key, so `?` is the page's; so is
AltGr, which Windows reports as Ctrl+Alt, so `@` typed with AltGr is the
page's `@`.

## One key-down, start to finish

Space, while paused. Steps 1 to 5 run inside the browser's keydown event,
before the listener returns.

1. `keyDowns`' listener: not in an editable element, not a chord. `" "` has a
   command, so its default is prevented. It gives `KeyDown(" ")` to the host.
2. The host ([`hosting.ts`][hosting]) first asks the world's clock, `CLOCK`,
   for its reading, `Time(Math.floor(performance.now()))`, and gives the pump
   both, the reading first. The pump ([`pump.ts`][pump]) queues them and
   drains.
3. The canvas holds `Sampled(Time, KeyDown)`. Its machine keeps the reading,
   and at the key-down gives the program `Sample(Time(now), KeyDown(" "))`.
4. `CANVAS`, a `tea.Parent` of the clock and the help, looks the key up in
   its `handed`: `"toggle"`, handed to the clock with the time and to the help
   alone. The clock, `Paused(shows)`, becomes `Running(now - shows, shows)`;
   the help is unchanged.
5. The pump compares the new output with the last. What the program holds has
   changed, as the running clock holds `Sampled(Time, Frame)`, so it causes
   `Hold`; `frames` (in `browsing.ts`) requests an animation frame. The view is
   unchanged, as the clock still reads `shows`, so nothing is drawn.
6. At the frame, `frames` gives `Frame()`. The host reads the clock again, and
   the clock is given `Sample(Time(now), Frame())`: `Running(origin, now -
origin)`. The view has changed, so the pump causes `Show`, and `drawing`
   hands the view to `show` in `main.ts`, which draws at `time / 1000` seconds,
   shows or hides the help, and writes the status line. `frames` then requests
   the next frame, while the program still holds `Frame`.

Space again: the clock is `Paused` and holds nothing, so `Hold` drops `Frame`
and `frames` cancels its request. While paused no animation frame is
requested. A step or a help key draws exactly one frame, as each changes the
view.

## What each part of your app becomes

| In `my-own-shadertoy`                                             | Here                                                                                                  |
| ----------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `main.ts`: `addEventListener("keydown", onKeyboardEvent)`         | `browsing.keyDowns(window, hasCommand)`, one of the world's modules in [`main.ts`][main]              |
| `main.ts`: `webGpuDemo()`, one clear, once                        | `shader(canvas)` in [`draw.ts`][draw]: set up once, then a draw for each view shown                   |
| `main.ts`: `showUncaughtErrors()`                                 | nothing: an error leaves the page in the console                                                      |
| `app.ts`: `State`, `update(s, c)`, `view(s, bindings)`, `initial` | a `tea.Machine`: `init`, `update`, `view`, and `subscriptions`, what it is given                      |
| `app.ts`: `Command`, a tagged object                              | a message class with `readonly` fields, told apart by `instanceof`                                    |
| `app.ts`: `view(s, bindings)`                                     | `Help(bindings)`: the bindings are the help's field, and its view is the lines                        |
| milestone 0.3: the loop that pauses and single-steps              | the canvas's `Clock`, and `frames`, which requests frames only while the program holds `Frame`        |
| milestone 0.4: `update` reads no clock, testable in node          | it holds: the time is given as a message, and `pnpm test` replays the canvas's traces with no browser |

A message is a value: an instance of a class whose fields are values, a
primitive, or a readonly array of values. A plain object such as
`{ tag: "Pan", dx: -10, dy: 0 }` is none (`isValue`, in
[`machine.ts`][machine]), and a run refuses an event, or a message given by a
subscription, that is none.

The canvas settles three of milestone 0.3's questions, each in one line of
`canvas.ts`, and you can change any of them: a step advances 16 ms; a pause
does not jump, as resuming moves `origin` on by the pause's length; and while
paused no frames are requested. Two of 0.4's: the tick is a message through
`update`, as sketched, `Sample(Time(now), Frame())`; and a step renders through
the same path as a tick, as each changes the view and every view shown is drawn
by `show`. A key-down, too, arrives with the time, so `update` reads no
clock.

## What does not carry over

- **A float, in a trace.** Your `Zoom` carries `factor: 1.25`. A program may
  carry a float, by your ruling (PROGRAM_FRACTIONS, in [the ledger][ledger]),
  and a run of the TypeScript takes it; but the wire writes only whole numbers
  ([`wire.ts`][wire]), so a run that carries one can be neither recorded nor
  replayed. By your ruling a trace should be able to hold one; no wire writes
  one yet. A ratio is two whole numbers, which the wire writes today: `factor` as 5 over
  4. Or zoom is a level `n`, and `1.25 ** n` is computed where it is drawn, as
  `time / 1000` is in `show`.
- **Chords and a held key.** `KeyDown` carries `key` alone, which you ruled
  good enough for now, so long as it can carry repeat and AltGr later
  (CANVAS_ACCEPTED): each is a field of `KeyDown`. So no program can bind
  Ctrl+S, and a held key repeats, each repeat a `KeyDown` like the first:
  holding `.` steps on every repeat, and holding Space pauses and runs in turn.
- **A frame number.** The canvas counts time, not frames. The "frame N" on the
  page counts draws, in `main.ts`, outside the program. To count frames, add a
  field to the clock's state, and one line to each of `update` and `view`.
- **Your GPU packages.** `draw.ts` calls `requestAdapter` and `configure`
  itself, as this repository cannot import `@repo/gpu-device` or
  `@repo/gpu-canvas-surface`.
- **What this page never met:** a resized canvas or `devicePixelRatio` (the
  size uniform is written once), and a lost device.

## What the design does not yet answer

- **A keymap that changes with the program's state.** This is the strongest
  case against it. The host prevents a key's default inside the event, before
  the program runs, so it must know which keys have a command beforehand; the
  page reads them once, from `BINDINGS`. A dialog with keys of its own would
  need the bindings in the program's view, which is a change to the Python.
- **Errors.** If the program or a module throws, the error leaves the
  listener or the frame callback, uncaught, and the pump has failed: every
  later give throws `Failed`, whose `cause` is the first error
  ([`pump.ts`][pump]), and a frame whose give throws requests no next one. Your `showUncaughtErrors()`
  would show each.

## Bringing it into `my-own-shadertoy`

Milestone 0.4 declines a generic app abstraction until a third use. This is
one: its warrant is the spec and its example programs, not three uses in your
app. And by your ruling there, 0.3's plain loop comes first, as what this is
judged against.

1. Copy `typescript/src/tea/` without its `*.test.ts` into your app, as
   `src/lib/tea/`: 2,450 lines. It imports with `.ts` extensions, so add
   `"allowImportingTsExtensions": true` to the app's `tsconfig.json`. With
   that, it, `canvas.ts` and this page's `main.ts` and `draw.ts` pass your
   `tsconfig.base.json`, `noUnusedLocals` and the rest.
2. Copy `src/canvas.ts` beside your `keys.ts`, and point its imports at
   `src/lib/tea/`. Change `BINDINGS` to your keys.
3. In `main.ts`, keep `showUncaughtErrors()`. Replace the listener and
   `webGpuDemo()` with this page's `main.ts`, and the setup at the top of
   `draw.ts`'s `shader()` with your `requestDevice()` and
   `getCanvasContext("webgpu", device)`. Add the help's `<pre id="help">` and
   the status line to your `index.html`, or draw them as you like in `show`.
4. Bring in `app.ts`'s pan and zoom as a third part beside the clock and the
   help: `CANVAS`'s row becomes `tea.MachineParallel(clock, help, panZoom)`,
   `handed` hands it its commands at place 2, and `shows` reads its view for
   the shader. Its `Pan` and `Zoom` are message classes; its keys join
   `BINDINGS`.
5. Delete `keys.ts`: its parts are in `canvas.ts` and `browsing.ts`, by the
   table above, and `app.ts` no longer imports its `Binding` and `helpLines`.

## The headless check

`pnpm page:check` ([`page.check.ts`][check]) serves the page with Vite, opens
it in Playwright's Chromium with WebGPU on SwiftShader, and presses keys. It
watches the page from outside: it counts animation-frame callbacks and keeps
each key-down to read `defaultPrevented`, with no help from the page. It
asserts, with no console errors:

- At load, one frame is drawn, and none after, with no animation frame
  requested.
- Space's default is prevented, and frames keep coming.
- Space again: no frame drawn, no animation frame requested.
- `.` draws exactly one frame, 16 ms on, and changes the canvas's pixels.
- `?` opens the help, whose text is the canvas's `Help.view`, and draws one
  frame.
- An unbound key's default is not prevented. A key typed into an `<input>` is
  not prevented, the input takes it, and nothing is drawn.

It needs Playwright's Chromium (`pnpm exec playwright-core install chromium`).
That a chord is neither given nor prevented, and AltGr is no chord, is checked in
[`browsing.test.ts`][browsing-test], by `pnpm test`.

[spec-canvas]: ../../spec/canvas/README.md
[program]: ../src/canvas.ts
[main]: main.ts
[draw]: draw.ts
[check]: page.check.ts
[browsing]: ../src/tea/host/browsing.ts
[browsing-test]: ../src/tea/host/browsing.test.ts
[hosting]: ../src/tea/host/hosting.ts
[pump]: ../src/tea/host/pump.ts
[events]: ../src/tea/browser.ts
[machine]: ../src/tea/core/machine.ts
[wire]: ../src/tea/record/wire.ts
[ledger]: ../../docs/dev/claims.kb/generalized-mvc.md
