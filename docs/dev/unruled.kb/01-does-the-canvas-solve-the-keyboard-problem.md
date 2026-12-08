# Does the canvas solve the keyboard problem?

Asked 2026-12-02, restated 2026-12-08. Your answer is the bridge plan's third
success criterion.

**The problem,** as your code has it: [`keys.ts`][keys] turns a key-down into a
command and stops at `run(command)`, whose body is a todo. Nothing carries the
command to a pure `update` and `view`, and nothing carries their result to the
frame loop that draws the shader (the ledger's KEYBOARD_PROBLEM).

**Open:** [`python/canvas.py`][canvaspy], 209 lines, with
[`spec/canvas/README.md`][canvas] beside it; then one run of it, record by
record, [`run-pause-step.jsonl`][trace].

**The question:** do you believe a program written this way solves what
`keys.ts` leaves undone? If not, what is missing or unconvincing?

**What stands behind it,** on 2026-12-08: the Python's 104 tests; five traces
it writes and replays; composition's laws, checked by the kernel session in
scratch Lean; and [the formal account][formal]. Not yet: the TypeScript, whose
[page][page] is the canvas of 2026-12-04, and the Lean in the build.

**The strongest case against:** the keymap now sits inside the program, which
is given every key-down. Your handler decides two things before a command
exists: it ignores a key typed into an editable element, and it calls
`preventDefault` only for a key that has a command. A browser's host must
decide both at once, inside the event, and nothing in the Python says how it
learns which keys have a command. The bindings are data a host can also read,
which is one answer, and nobody has built it.

**If you say nothing:** the TypeScript port and the Lean go ahead on the
Python as it stands. A "no" after the port costs the port's rework wherever
the gap is in the design and not in the page.

**Your answer lands in:** the ledger's ACCEPTANCE, and the plan's wave 1
checkbox.

**Your answer:**

[keys]: ../../../../my-own-shadertoy/apps/bukzor-shadertoy/src/pages/canvas/keys.ts
[canvas]: ../../../spec/canvas/README.md
[canvaspy]: ../../../python/canvas.py
[trace]: ../../../spec/canvas/traces/run-pause-step.jsonl
[formal]: ../formalization.md
[page]: ../../../typescript/page/README.md
