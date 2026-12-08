# Does the canvas solve the keyboard problem?

Asked 2026-12-02, restated 2026-12-08. Your answer is the bridge plan's third
success criterion.

**The problem,** as your code has it: [`keys.ts`][keys] turns a key-down into a
command and stops at `run(command)`, whose body is a todo. Nothing carries the
command to a pure `update` and `view`, and nothing carries their result to the
frame loop that draws the shader (the ledger's KEYBOARD_PROBLEM).

**Open:** [`python/canvas.py`][canvaspy], 213 lines, with
[`spec/canvas/README.md`][canvas] beside it; then one run of it, record by
record, [`run-pause-step.jsonl`][trace].

**The question:** do you believe a program written this way solves what
`keys.ts` leaves undone? If not, what is missing or unconvincing?

**What stands behind it,** on 2026-12-08: the Python's 145 tests and the
seven traces it writes; the Lean in the build, which proves composition's laws
and replays those traces, and 1800 more drawn at random from the Python; the
TypeScript's core, record and browser host, which replay them too; and
[the formal account][formal]. Not yet: the [page][page], which is still the
canvas of 2026-12-04.

**The strongest case against,** as it now stands. The earlier one is answered
in [the TypeScript's browser host][host], 95 lines: it ignores a key typed into
an editable element, by your `isEditable`, and prevents the default only for a
key the program's bindings name, before the program runs. It learns which keys
those are from the bindings, read as data. What remains:

- A key-down carries `key` alone, where your `KeyInput` picks `repeat`,
  `ctrlKey`, `metaKey` and `altKey` too. So no program can bind a chord, or
  tell a held key from a pressed one. As built today Ctrl+R resumes the canvas
  where the browser would reload the page; that is sent back, and the host can
  mend it by leaving chords to the browser.
- The keys that have a command are fixed for the program's life. A keymap that
  changes with the program's state, as a dialog's own keys would, needs the
  bindings in the view, which is a change to the Python.

**Should a key-down carry what your `KeyInput` picks?** My position: not yet.
The host leaves chords alone, and the event grows the day a program binds one
or must tell a repeat; it costs the Python's event and both canvas traces.

**If you say nothing:** the page is built on the Python as it stands, and a
key-down stays `key` alone. A "no" after the page costs its rework wherever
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
[host]: ../../../typescript/src/tea/host/browsing.ts
