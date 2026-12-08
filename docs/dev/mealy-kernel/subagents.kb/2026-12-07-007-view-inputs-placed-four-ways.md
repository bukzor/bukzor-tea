---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md # the Lean rules there do not apply to this unit
  - /spec/README.md # "Composition", "The host", "The wire"
  - /python/counter.py
  - /python/tea/par.py
  - /python/tea/host.py
  - /python/tea/changes.py
  - /python/tea/testing.py
  - /python/tea/wire.py
  - /python/tea/monitor.py
  - /python/canvas.py # `Canvas.view`: a parent written by hand lays out its parts' views
  - /trash/057/probe.py # the fault; read-only
---

# Sketch: an input a part's view names, placed four ways

**Parent:** [the kernel session's sub-agent units](../subagents.md)

## Problem Statement

A design sketch, in scratch, to compare four mends of one fault. Nothing under
`/python/` or `/spec/` changes.

**Do not open** `/trash/058/`, or any file under `/python/.claude/` numbered
above 057: another session answers the same question blind, and so must this.

The fault: `Par` (`/python/tea/par.py`) places messages, causes and
subscriptions, and not its parts' views. A view names the event its button gives
(`Button("+", Increment())`, `/python/counter.py`), in no place, and an event in
no place reaches every part that holds it. So in `Par(Counter(), Counter())` one
click of the first's "+" shows `(1, 1)`.

**Setup.** From the repo root:
`mkdir -p trash/bridge-021 && git archive HEAD python spec | tar -x -C trash/bridge-021/`;
record `git rev-parse --short HEAD`. `git init` the copy and commit it. Run
checks from `trash/bridge-021/python/` with the tools in `/python/.venv/bin/`
(pyright, ruff, pytest, and `python traces.py` as `/python/README.md` says).
Each form below is its own branch from the baseline commit, so its diff can be
counted alone.

**Baseline, on every branch: a drawer.** In a new test file, write a world's
module of `Show` for tests, a toy drawer: handed `Show(view)` and a `give`, it
keeps both, and has a method that clicks a button, found in the latest view by a
path of indexes or field names, by giving the event the button names through the
`give` handed with that `Show`. It walks tuples and dataclass instances. On the
baseline, a test shows the fault: `(1, 1)`.

Three programs to click in, on every form:

- P1: `Par(Counter(), Counter())`; click the first's "+". Wanted: `(1, 0)`.
- P2: `Par(Counter(), Par(Counter(), Counter()))`; click the middle one's "+".
  Wanted: only the middle counts.
- P3: a parent written by hand, as `Canvas` is: it holds
  `Par(Counter(), Counter())`, hands messages and causes through unchanged, and
  its view is a dataclass of its own, `Board(right, left)`, with the parts'
  views swapped. Click the "+" of the first part (shown under `right`). Wanted:
  only the first counts.
- P4: a single machine, no `Par`, whose own view is a pair of buttons,
  `(Button("-", Decrement()), Button("+", Increment()))`. Click "+". Wanted: it
  counts 1.

**Form A, the host places by position.** `Par` unchanged. The drawer gives a
click as `First(event)` if the button is under index 0 of a 2-tuple, `Second`
under index 1, nested likewise.

**Form B, the view is placed.** `Par.view` returns `(First(v1), Second(v2))`.
The drawer, walking down to a button, wraps the event in each place it passes
through, outermost last.

**Form C, the view is mapped.** A marker class in `tea/`, `Input(event)`, for an
event a view names: `Button("+", Input(Increment()))`. `Par.view` walks each
part's view (tuples and dataclass instances, as `wire.encode` walks a value) and
replaces each `Input(e)` by `Input(First(e))`, or `Second`. The drawer gives
exactly the event the `Input` holds, and knows no place.

**Form D, the place beside the event.** Only if A to C are done within the hour.
`/trash/017/` is a git repository holding an earlier sketch (commit `73aee45`)
in which no event is wrapped and `host.give(event, to=(First,))` addresses a
part. Clone it to `trash/bridge-021/d/`, copy `counter.py` in, and do form B
there, the drawer giving `give(event, to=address)`. Report P1 to P4 and nothing
else.

**The second question, on form B only.** Two parts whose classes share a bare
name cannot be read back from one trace: `wire.vocabulary` refuses two modules
that both define `View`. Write two tiny modules that each define a machine and a
dataclass `View`, differing in fields. Monitor `Par` of the two
(`tea/monitor.py`), write its records with `wire.encode`, and read them back
with a decoder that takes a vocabulary for each place: under `First` it reads
names from the first module, under `Second` from the second, elsewhere from both
where they do not collide. Report whether every record reads back equal, and
list anything of a part that a record holds under no place (so a place could not
say whose it is).

**Report**, for each form, in this file's Final report:

- P1 to P4: what was shown, against what was wanted.
- Lines added and removed outside tests, per file (`git diff --stat`).
- Which existing tests had to change, and why. Whether `counter.py`, `ask.py`,
  `canvas.py` had to change.
- Which files under `spec/*/traces/` `python traces.py` now writes differently,
  and one changed line of each, before and after.
- What the drawer's author has to know or do that nothing checks. If the drawer
  did it wrong (ignored the place, or the position), what would refuse it: an
  error, a type, or nothing.

Do not polish: a form is done when its tests show what it does. Say plainly what
you did not finish.

**Scope (only these files):** `/trash/bridge-021/`; this file's sections below.
Commit this file alone, by path.

## Steps

- [x] Setup, forms A, B, C (branches from `base`), B's second question, D.

## Decisions

- P4's count is read from monitor records ("counts 1": one `Updated`,
  `Increment()`). A reads only 2-tuples as places. P3 under B and C keeps what
  `Par.view` returns.

## Open Questions

- Not run: form C's walker on a view dataclass with an `init=False` field.

## Final report

Where: `trash/bridge-021/python/`, branches `form-a` (5e5ca88), `form-b`
(0890bef), `form-c` (52d36b7), `form-b-vocab` (513eb71), from `base` (10277c1),
repo HEAD `53d086c`; D in `trash/bridge-021/d/` (33f6095). Per branch:
`basedpyright` 0 errors, `ruff` clean, `pytest` passes (A 92 + 2 xfail, B 94, C
94, B-vocab 100).

P1 to P4, shown (wanted: `(1,0)`; only middle; only first; one `Increment`):

- Baseline: `(1,1)`; `(1,1,1)`; `(1,1)`; P4 counts 1.
- A: P1, P2 as wanted; P3 `(1,1)`; P4 counts 0 (`Second(Increment())` dropped).
- B, C, D: all four as wanted. D with `to=()` gives P1 `(0,0)`, with `to=None`
  `(1,1)`.

Outside tests (`git diff --numstat base`), and existing tests changed:

- A: none.
- B: `tea/par.py` +6 -3, `canvas.py` +1 -1 (`.value`); `counter.py`, `ask.py`
  unchanged. Tests `ask_test` (2), `book_test`, `tea/host_test`, `tea/par_test`
  (6 cases) compare or unpack a `Par` view, now a placed pair.
- C: `tea/par.py` +32 -3, `tea/input.py` +16, `counter.py` +6 -2, `tea/tea.py`
  +1; `ask.py`, `canvas.py` unchanged. Test `counter_test`: the `Button` holds
  an `Input`.

`python traces.py` writes differently (`canvas/` and A: none):

- B `ask/traces/two-side-by-side.jsonl`, 11 of 33 lines:
  `"view": [{"View": {"total": 0}}, ...]` to
  `"view": [{"First": {"value": {"View": {"total": 0}}}}, {"Second": ...}]`.
- B `counter-and-book/traces/clicked-up-up-down.jsonl`, 6 of 18:
  `"view": [[Button, 0, Button], "Loading..."]` to
  `"view": [{"First": {"value": [Button, 0, Button]}}, {"Second": ...}]`.
- C the same file, 6 of 18: `"clicked": {"Increment": {}}` to
  `"clicked": {"Input": {"event": {"First": {"value": {"Increment": {}}}}}}`.

The drawer's author, unchecked. A wrong drawer (bare event, places in the wrong
order, the `Input` itself, a parent that unwraps) counts `(1,1,1)`, `(0,0,0)`,
`(0,0,0)`, `(1,1)` with no error; `Give` takes any `Event`, so no type refuses.

- A: which 2-tuples a `Par` made; nothing marks them (wrong in P3, P4).
- B: wrap in each place passed, outermost last; a parent must keep the wrapper.
- C: give `Input.event`, no place; a button not made an `Input` is unplaced.

B, second question (`places_vocabulary_test.py`; `alpha.py`, `beta.py` each with
`Msg`, `View`, `Pulse`, a subscription): `vocabulary(alpha, beta, ...)` refuses.
Read by place, all 9 records read back `same`; `Updated.message` and
`Showed.view` are `==` too; `Held` is not (a class reads as a name,
`Each(source="Msg")`). Under no place: an `InPlace`'s `subscription`, beside its
`place` field (`Pulse`, the source name `Msg`); a decoder not told that fails on
`Held`. Not done: a nested `Par` (the decoder switches vocabulary at any
`First`/`Second`). D's other tests not followed up (18 fail).
