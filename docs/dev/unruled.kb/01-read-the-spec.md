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

## Answered in chat, 2026-12-04

Taken down by the session `unruled-01-read-the-spec`, for the coordinator to
file. The review itself, reading the spec, is still open.

> [!@bukzor] 2026-12-04, sensatim:
>
> - There are three goals, closed in this order: TEA-first is complete; we have
>   a generalized MVC; it is practically useful. The keyboard demo is evidence
>   toward the first two before it is a thing to use.
> - TEA_FIRST is a tentative, good-enough stipulation, not a requirement.
> - Whole numbers only is fine for the formal side, meaning traces and
>   conformance. Whether an end-user's program may carry a fraction stays
>   undetermined.
> - The clock as a level-input is preferable to a tick message, to a read
>   command with a reply, and to keeping the clock outside `update`.
> - "Additionally" meant in addition to the counter-plus-HTTP example: two
>   demos are evidence against overfitting. Counter-plus-HTTP is therefore
>   owed.
> - What stands between the built slice and a generalized MVC is recorded as
>   open claims, for later milestones, and is not worked now.

> [!@bukzor] 2026-12-04, sensatim, on reading `python/canvas.py`:
>
> - The key handler and the help text are missing from the program. The keymap
>   belongs in the pure part, turning a raw key-down into a command, and the
>   help lines come out of `view`, computed from the keybinds as data. This
>   also answers `03-canvas-help-overlay.md`: one boolean is not convincing.
> - Pausing should be confined to a part of its own, so that the part that
>   feeds the shader is handed a time and knows nothing of pausing. Parts wired
>   by hand inside one program are close to what was expected.
> - `init` should not have to guess: it should be able to ask for the world
>   data it needs.
> - `subscriptions` returning `[]` read as "no key can arrive". The spec owes a
>   sentence on why keys need no subscription.
> - Routes as strings and the level-input as a raw dict are good enough for the
>   spec. An end-user wants members a type checker can check.
> - A part that holds no state is a function. A machine is what is registered
>   with the runtime, by an explicit call; an annotation is a later, optional
>   layer.

The hand-wired canvas that was discussed is `trash/canvas_nested.py`, untracked,
in the working tree of the session named above.

> [!DRAFT] agent-authored 2026-12-04 by the same session, vetoable: what those
> open claims are.

The ledger already holds most of them open: no group of either kind is built
(V0_BUILT), INTERLEAVED_AS_SCHEDULED, FINITE_GAP, TIMING_RELATIONS, LIVENESS,
RULES_AS_TRACE_PREDICATES, TS_EVIDENCE, DOMAIN_MODELING, CANCEL_FATE. Three it
lacks:

- Is every port an edge or a level? EDGE_LEVEL says so, and nothing has tried
  a port that fits neither well: pointer movement, or a stream with
  backpressure.
- Is the design fitted to its own examples? The spec, both programs and the
  traces were written together. A program that existed first, in a domain
  other than UI, would answer.
- Does the built slice stand for the rest? The spec declares stop, restart,
  failure and cancellation absent, so RESTART_SPLIT, NO_REPLAY, FAIL_POLICY,
  OWNED_RESOURCE and MEMBERSHIP have no machine behind them.

[spec]: ../../../spec/README.md
[canvas]: ../../../spec/canvas/README.md
[ask]: ../../../spec/ask/README.md
[page]: ../../../typescript/page/README.md
[tea]: ../../../python/tea.py
[canvaspy]: ../../../python/canvas.py
