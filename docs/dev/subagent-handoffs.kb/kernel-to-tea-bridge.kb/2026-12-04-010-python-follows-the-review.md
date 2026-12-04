---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md
  - docs/dev/unruled.kb/01-read-the-spec.md # the owner's answers of 2026-12-04, both blocks
  - .claude/todo.md # what the review leaves owed, by site
  - spec/README.md # as it stands, and its seven `[!TODO]` callouts
  - spec/canvas/README.md # its callout
  - python/canvas.py # the owner's reference: read it before anything else in python/
  - python/tea.py # its three `# TODO` comments
---

# `/python/`: every ruling of the owner's review, in the code the owner reads

**Parent:** [the bridge plan][plan] (wave 4)

## Problem Statement

On 2026-12-04 the owner reviewed the spec by reading the Python, and reworked
`python/canvas.py` with a session of their own. That file is now the reference
for the canvas: four parts wired by hand, the keymap inside the program, pausing
confined to a clock, the help lines computed from the keybinds. What else they
ruled is written down where it applies: as `[!TODO]` callouts in the spec, as
`# TODO` comments in `python/`, and in the two quoted blocks of unruled 01.

Make `/python/` embody each of those rulings that bears on the code, so that the
owner can read one coherent package and say whether it is right. Python goes
first because it is what the owner reads; the spec's prose, the Lean, the
traces and the TypeScript will then follow your code, in later units. A shape
you choose here is repeated in four places, so prefer the one a reader holding
only `python/` would call obvious.

What the rulings ask of the code, as the coordinator reads them. The owner's
words, at their sites, outrank this list:

- A program is a frozen dataclass implementing an interface a type checker
  checks, with `update`, `subscriptions` and `view` as methods and its constants
  (the canvas's keybinds) as fields. `init` takes the level-input and does not
  guess.
- A part that has state (the clock, the help) groups its functions the same
  way. A part with no state stays a function. Asked on 2026-12-04 whether such
  a part, wired by hand, is a machine, the owner said: "I think it's *better
  represented* by a Machine, but I could be wrong." So give a stateful part
  the machine's own shape, with what it is handed as an edge-input (a command:
  it happened once) told apart in its types from what it is handed as a
  level-input (the time: a sample). Only the outer program is registered with
  the runtime, by an explicit call.
- A route is the name of a kind of message and nothing more. An author gets a
  checked type per kind of message, and the name as a string exists only on the
  wire. `Cmd.reply` names a kind of message too.
- Every source of messages is named by an output of the program: a subscription
  for an outside source, a command's `reply` for an outcome. The pump wires no
  adapter the program did not ask for. A subscription whose source sends
  messages (`"keydown"`, a tick every 20 ms) differs from one that asks for the
  views to be re-read (`"frames"`), and a subscription may carry parameters.
- No bare `str` or `dict` where a checked type could stand: routes,
  subscriptions, the level-input, `Data` that a program narrows.
- `None` given to `step` is a sample, not an arrival: rename it, in the loop
  and the pump.

Where a ruling leaves a choice open, make it, and record it in Decisions with
the alternative you declined. Delete each `# TODO` comment as you discharge it.
`ask.py`, `pump.py` and the tests follow the same shapes as the canvas.

The traces under `spec/` are stale against this code and stay so until the
spec and the Lean follow: do not edit `/spec/`, and do not bend the code to keep
a trace replaying. `replay_test.py` already fails on the five canvas traces.
Say in the Final report exactly which replay tests fail after your work and
why each does, and what the wire (the trace's records) must change to carry
your shapes: that list is the next unit's input.

**Checks:** `pyright` strict and `ruff` clean; `pytest` passes everything but
the replay tests you list.

**Scope (only these files):** `/python/`, and this file's sections below.

## Steps

- [x] `wire.py`, `tea.py`, `canvas.py`, `ask.py`, `pump.py`, with their tests
- [x] `replay.py` and its test, `README.md`; checks

## Decisions (mine, open to veto)

- A stateful part implements `Machine`: `init(level)`, `update(state, edge,
  level)` with edge-outputs, and `view`. That is the Lean `Ports` record, and
  `Program` extends it with `subscriptions`. I declined `Ports` as a name (it
  reads oddly on a clock) and a `Part` without edge-outputs. Parts' outputs are
  typed `Never` and forwarded, so the checker would catch a part that sent any.
- A kind of message is a frozen dataclass of at most one field, named on the
  wire by its class name. I declined a `route` ClassVar, which the author would
  still have to write.
- Requests and the view are typed too: the owner ruled out bare dicts.
- `init` runs in the first `step` (`loop` is None before it), and `unsent` is
  gone. I declined `start(program, level)`, whose level-input no trace records.
- The subscriptions are `Frames`, `KeyDowns(send)` and `Inbox(send)`, which is
  the asker's outside source. `Every` is unbuilt because nothing uses it. I
  declined `Port` as a name, because the ledger already uses the word.
- The pump compares level-outputs with `==`, leaving `equal` to replay alone.

## Open Questions

- The wire below will be copied into the spec, the Lean and the TypeScript,
  which makes it costly to undo once wave 5 lands: veto it before then. Python
  class names become wire names.

## Final report

**Checks:** pyright strict and ruff are clean. pytest gives 6 passed and 10
failed, and the 10 are exactly `it_replays_every_trace_exactly`:

- canvas: four traces fail with KeyError `/key`, because a route is now a kind
  name. hand-written fails at line 1, where subscriptions are
  `[{"KeyDowns": "KeyDown"}]` against `[]`.
- ask: three fail with KeyError `/ask`, and dispatches-on-the-reply-route with
  KeyError `/answer`. replies-nobody-is-owed fails at line 1, where the request
  is `"Hello"` against `"hello"`.

**The wire must change** (`python/replay_test.py` holds worked lines):

1. A route is a kind name. `/key` becomes `KeyDown`, whose value is the raw key
   (unbound keys are ignored), and `/ask` and `/answer` become `Ask` and
   `Answer`, as does the `edge_out` reply. The segment grammar goes.
2. Requests and subscriptions are written `"Name"` or `{"Name": payload}`:
   `"Hello"`, `{"Double": n}`, `{"Inbox": "Ask"}`. The canvas has
   `{"KeyDowns": "KeyDown"}`, plus `"Frames"` while running.
3. The canvas view is `{"shader": {"time": t}, "help": null | [lines]}`.
4. `init` reads the first line's `level_in`. The canvas starts paused at
   `origin = frozen = now`, and every view time is unchanged.

**Deviations:** `Part` became `Machine`, per the amended brief. The asker
gained `Inbox`, and the pump test's host runs only the sources it subscribes to.

**What I would simplify:** `Canvas.subscriptions` reads `state.clock.frozen`,
so pausing leaks out of the clock, and a clock view of `(time, running)` would
confine it. `replay.Wire` lists each program's kinds by hand.

[plan]: ../kernel-to-tea-bridge.md
