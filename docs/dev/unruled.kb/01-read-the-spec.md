# Read the spec, and say whether you believe it

Asked 2026-12-02, restated 2026-12-07. Your answer closes wave 1 of the bridge
plan and is its third success criterion.

**Open:** [`spec/README.md`][spec], then [`spec/canvas/README.md`][canvas], as
the session `python-rationalize` rewrote them on 2026-12-06 to state the design
the Python holds. The same thing in Python is [`python/canvas.py`][canvaspy],
written with [`python/tea/`][tea]. You have read and ruled on that Python daily
since 2026-12-04, so this asks only for the verdict.

**The question:** do you believe a program written this way solves what
`keys.ts` leaves undone? If not, what is missing or unconvincing?

**What stands behind it:** the Python's own tests, and three traces it writes.
The Lean loop and the TypeScript binding state the design of 2026-12-04 and
fail on those traces until they follow; [`typescript/page/`][page] is the
canvas of that date.

**If you say nothing:** the Python goes on being reshaped under your rulings,
and the Lean, the ledger and the TypeScript follow it once it settles (the
ledger's PYTHON_REFERENCE).

**Your answer lands in:** the ledger's ACCEPTANCE, and the plan's wave 1
checkbox.

[spec]: ../../../spec/README.md
[canvas]: ../../../spec/canvas/README.md
[page]: ../../../typescript/page/README.md
[tea]: ../../../python/tea/
[canvaspy]: ../../../python/canvas.py
