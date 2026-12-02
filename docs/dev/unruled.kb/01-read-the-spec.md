# Read the spec, and say whether you believe it

Asked 2026-12-02. This is the review that closes wave 1 of the bridge plan.

**Open:** [`spec/README.md`][spec], then [`spec/canvas/README.md`][canvas]. The
canvas page is the one that answers your keyboard problem: its last section
before the trace walks a key-down to a drawn frame. The same thing in Python,
following the spec's names and order, is [`python/tea.py`][tea] (160 lines) and
[`python/canvas.py`][canvaspy] (64 lines).

**Or start from the running thing:**
`cd typescript && pnpm install && pnpm page` opens the canvas in Chrome (Space,
`.`, `r`, `?`), and [`typescript/page/README.md`][page] is written to you as the
author of `keys.ts`: your `run(command)` filled in, what each part of your app
becomes, what does not carry over, and what is left for you to do.

**What stands behind it:** the loop is defined in Lean on the kernel's
`Machine`, with its laws proved. Ten trace files under `spec/*/traces/`, eight
of them generated from that Lean loop, replay exactly in both the Python and the
TypeScript, each written from the prose alone by an agent that never saw the
other.

**The question:** reading these, do you believe a program written this way
solves what `keys.ts` leaves undone? If not, what is missing or unconvincing?

**If you say nothing:** work continues on the spec as written. Wave 2 (the Lean,
the Python and the TypeScript) was started on 2026-12-02 without waiting, so a
change you ask for later means rework in up to three places. It is all in new
directories and nothing is lost.

**Also yours here:** on 2026-12-02 you asked to "additionally" see the keyboard
case. I read that as wanting the keyboard example beside one with requests and
replies, so the spec has two: the canvas, and a small "asker" at
[`spec/ask/README.md`][ask]. If you meant something else, say what.

**Your answer lands in:** the spec itself, and the plan's wave 1 checkbox.

[spec]: ../../../spec/README.md
[canvas]: ../../../spec/canvas/README.md
[ask]: ../../../spec/ask/README.md
[page]: ../../../typescript/page/README.md
[tea]: ../../../python/tea.py
[canvaspy]: ../../../python/canvas.py
