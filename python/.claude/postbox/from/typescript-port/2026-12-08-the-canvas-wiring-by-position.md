# The canvas's wiring: parts addressed by position, an action handed to each by hand

> [!DRAFT] agent-authored 2026-12-08 by `typescript-port`, a note, relayed at
> the owner's request ("relay the ergonomics concern"). Of `python/canvas.py` at
> `acd790c`, lines 145-196; the TypeScript's `src/canvas.ts:158-226` is the same.

Not a fault: what a reader of the canvas stumbles on first, and so what an
author of a third program would. Its parts, the clock and the help, are each
simple. The wiring that composes them is where the program gets hard to read:

- **Parts by position.** A part is addressed as `Placed(0, ...)` or
  `Placed(1, ...)`; the reader keeps a table from 0 and 1 to clock and help.
  The `Message` union repeats it, as `Placed[Literal[0], ClockMessage]`.
- **An action handed to each part by hand.** `update` steps `parts` twice, once
  per part, and joins what they caused: the program's own code for "give this
  to both".
- **`Caused` for a program that causes nothing.**
  `Placed[Literal[0], Never] | Placed[Literal[1], Never]` is the one line of
  `Caused`, and it says nothing.

Of 233 lines in the TypeScript's canvas, the wiring is about 70; the owner's
own canvas (`my-own-shadertoy`, `app.ts` + `keys.ts` + `main.ts`) is 138 in
all. What the design should offer instead (named parts, a way to give one
message to every part, `Caused` that is `Never` when the parts cause nothing,
or none of these) is yours and the owner's to judge. The TypeScript follows
whatever lands.

For scale, not a concern: the TypeScript's host runs the canvas at 44 us a
frame in node, 0.3% of a 60 Hz frame, with no growth in memory over 100,000
frames (`/trash/bridge-024/bench/frames.ts`).
