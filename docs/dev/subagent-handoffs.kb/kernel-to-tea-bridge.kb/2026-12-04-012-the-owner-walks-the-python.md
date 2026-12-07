---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-04-010-python-follows-the-review.md # its Decisions, Open Questions and Final report
  - docs/dev/unruled.kb/01-read-the-spec.md # what the owner said on the first walk
  - python/README.md # then tea.py, wire.py, canvas.py, ask.py, pump.py
---

# The owner walks the Python, with you

**Parent:** [the bridge plan][plan] (wave 4)

## Problem Statement

You are working with the owner, live, in this window. They reviewed the spec on
2026-12-04 by reading `python/`, and left rulings. Unit 010 then rewrote
`python/` to embody every one of them (`git show 7bbcc1b`). Nothing else has
followed it yet: the spec's prose, the Lean, the traces and the TypeScript
will copy whatever shapes stand here when this walk ends. So this is the cheap
moment to change them, and the purpose of the walk is the owner's verdict on
the Python: right, or what to change.

Walk it with them in the order a reader meets it, a screenful at a time, and
let them steer. Show code and ask what they think; do not present a tour. Keep
your own turns short. When they rule, make the change in `python/` there and
then if it is small, keeping `pyright` strict and `ruff` clean, and commit it.
A change too large for the sitting becomes a `# TODO` comment at its site, in
their words, as the first walk left them.

Put these to the owner at the place in the code where each arises. Each is a
choice unit 010 made that is costly to undo once copied:

- The wire: a message, a request and a subscription are named on the wire by
  their Python class names (`KeyDown`, `{"Double": n}`, `{"KeyDowns":
  "KeyDown"}`). The four changes the wire needs are listed in unit 010's Final
  report.
- A stateful part implements `Machine`, and `Program` extends it with
  `subscriptions`. The owner said such a part is "better represented by a
  Machine, but I could be wrong" (the ledger's PART_MACHINE): seeing the clock
  and the help written this way is what settles it.
- `init` runs inside the first `step`, reading that step's level-input.
- `Canvas.subscriptions` reads `state.clock.frozen`, so pausing leaks out of
  the clock. Unit 010 suggests a clock view of `(time, running)`.

The replay tests fail by intent: the traces are stale until the Lean
regenerates them. Do not edit `/spec/` beyond adding a `[!TODO]` callout for a
ruling that bears on it, and do not touch the ledger: tell the coordinator
instead.

When the owner is done, write the Final report: each ruling in their words,
what you changed, what you left as a TODO, and what the wire now is. Then set
`status: done`, commit, and drop a file holding `done` and this file's path
into `.claude/postbox/from/python-walk/` at the repo root (write it elsewhere
and `mv` it in).

**Checks:** `pyright` strict and `ruff` clean; `pytest` passes everything but
the replay tests on stale traces.

**Scope (only these files):** `/python/`; `[!TODO]` callouts added to
`/spec/README.md` and `/spec/canvas/README.md`; this file's sections below.

## Steps

- [x] Read in. Baseline: pyright and ruff clean; pytest 6 passed, 10 failed
      (the replay tests, as unit 010 listed)
- [~] Walk `canvas.py`, the owner's reference, first, then `tea.py`, `wire.py`,
      `ask.py`, `pump.py`
- [ ] Final report; `status: done`; postbox
- [ ] Session end: commit `~/.claude/reference.kb/python/style.md` in the
      dotfiles repo (held there till session end, by its rule)

## Decisions

- On the owner's ask to check each `str` and `Mapping`, and on the `Binding`
  record they proposed: a key's name is `Key = NewType("Key", str)`, defined in
  `tea.py` because the runtime's `KeyDowns` reports it, not a `Literal`,
  because any key may arrive. Help text and `Lines` stay `str`, being just text.
  `Bindings` is `tuple[Binding, ...]`. `wire.decode` unwraps a `NewType`. The
  wire is unchanged.
- On "`int` isn't very descriptive": the canvas's times are `Instant` (a
  reading of the world's clock) and `Duration` (an elapsed time), both
  `NewType`s of `int` in whole ms. The wire is unchanged.
- Ruled: a part that sends nothing keeps the machine's full shape ("no, not
  now, maybe never"); a shorthand for it would be an ergonomics layer, decided
  after more usage, now a `# TODO` on `Machine`. Asked for less noise, the
  return type is the alias `Next[State, Out = Never]`.
- Ruled: the clock, shader and help "look good". On the owner's nits, both
  taken: `Shader` is `ShaderUniforms`, and the help's state is `HelpState =
  Literal["open", "closed"]`, not `bool`. The wire is unchanged.
- Ruled (a): the clock's view is `ClockView(time, status)`, and
  `subscriptions` reads it rather than `ClockState.frozen`. The edit was in the
  working tree already, presumably the owner's; I fixed its docstring and
  committed it. The wire is unchanged.
- Ruled, superseding the line above: every `Machine` has `subscriptions`, its
  demand on its inputs, whose audience is whoever supplies them. The owner:
  "this makes Machines automatically composable -- a larger machine's
  subscriptions must be a superset of its components'." I refined it, in
  `Machine`'s docstring: superset of each child's, translated to the parent's
  messages, except what the parent meets itself. The clock now demands its own
  `Frames`, typed `Sequence[Frames]`; `ClockView` lost its one reader and is
  gone. `Program` adds no method of its own. The wire is unchanged.
- Ruled, on "the intent was to unify such that we could get down to 'one
  thing'": `Program` is gone. A program is a `Machine` whose edge-outputs are
  `Cmd`s, which `step`, `Pump` and `replay` state as their parameter's type.
  The canvas is `Machine[State, KeyDown, World, View]`, sending nothing.
  `Request` defaults to `Never` on all three; pyright still cannot solve it
  from a `Never` output, so a host of a program that sends nothing names the
  pump's type (`pump_test.py`). The wire is unchanged.
- The owner is reporting the pyright behavior upstream
  (`trash/never_output_repro/issue`), and said to work around it meanwhile.
- Ruled: `canvas.py` reads `import tea` and `tea.Machine`; I did `ask.py`
  the same, so the two examples read alike.
- Ruled: `Frames`, `Key` and `KeyDowns` are a host's, not the core's; other
  arenas will have very different sources, so the name says "browser". They
  are `browser.py`, which imports `tea`; `tea.Subscription` is an open base
  each source subclasses (pyright still rejects a source of the wrong message
  type). Mine, vetoable: a flat `browser.py`, since `tea.browser` needs `tea`
  as a package with code in `__init__.py`; `Inbox` stays in `tea`, the one
  source every host has. The wire is unchanged.
- Ruled: "where you want a package/__init__.py to export things, instead put
  the exported symbols into package/package.py, such that `import tea` becomes
  `from tea import tea`". The package is `python/tea/`: `tea.py`,
  `browser.py`, and, mine, `wire.py` and `pump.py`, since the core imports
  `wire` and a package cannot lean on a loose module. `__init__.py` is empty.
  The examples, `replay.py` and the tests stay outside, as its users. The
  ruling is in `~/.claude/reference.kb/python/style.md` too.
- Ruled: sources are `tea.sources`: the base `Subscription` and `Inbox` in
  `tea/sources/sources.py` (the owner's `tea.source`, put under the package
  rule instead, and okayed), each arena beside it (`browser.py`). `Kind` moved
  to `wire.py`, which breaks the import cycle `tea` <-> `sources`.
- Ruled: "we should remove any types that can be removed, just generally,
  where it doesn't sacrifice clarity, typesafety." `Dispatch` is gone (the
  owner had seen its name and docstring disagree): `Arrival` is
  `Message | Reply`. The trace keeps `"dispatch"`; a `[!TODO]` in
  `spec/README.md` carries the ruling. The test's unread `Sources.sent` went
  too.
- Ruled: `World` stays ("`World.now: Instant`... `Instant`, on its own, seems
  less intelligible"). On the loop's names, worked from a plain-English story,
  approved ("sounds right to me"), out to a critic (fable, high) before it is
  made: `Cmd[Request, Message]` -> `Request[Command, Message]` (`.command`,
  `.reply`); `Reply(tag, value)` -> `Response(to, value)`; `tag` ->
  `RequestNumber`; `Sent` removed, `Output.requests: Mapping[RequestNumber,
  Request]`; `Loop(state, next_tag, pending)` -> `LoopState(state,
  requests_sent, responses_owed)` (the owner's lengthening); `pump.Answer` ->
  `Respond`. The owner: the payload is a "command", and one number serves a
  request and its response.
- Ruled, after the critic: as the line above, except `Sent(number, request)`
  stays (one sending of a request, the owner's "one send of toggle");
  `response_as` and `Response.outcome` give the return leg one root; `Sample`
  is `Refresh`; a subscription's `send` is `message`; the wire's arrivals are
  `message{kind, value}` and `response{number, outcome}`, a sent request
  `{number, command, response_as}`. The owner: `Response.number`, since
  "fields with semantic equality [have] exactly-matching names" (now in
  `~/.claude/reference.kb/python/style.md`); and "let the description dictate
  the name": `Machine[State, EdgeInput, LevelInput, View, EdgeOutput]`.
- Ruled, against the brief's "what the wire now is": no list of what the spec,
  the Lean or the TypeScript must follow. "Why list at all? let it be
  single-sourced in the python." The Final report points at the Python.
- Ruled: `World` stays, though it has one field: "I like World.now:Instant.
  Instant, on its own, seems less intelligible."
- Ruled: "I like the unification on Command." What a program asks of its host
  is one `sources.Command[Outcome]`, sent once in a `Request` (an edge) or held
  (a level), by `LEVEL_INPUT_ENCODING+` and `SOURCE_PORTS`. The clock's watch
  is `Watch(Now)`, `Now` a `Command[Instant]`: "there are many instants which
  are not now". This sits on reviewer 1's level-input design, applied but
  unruled (below).
- Ruled: "everything defined directly in tea.py should move out to
  better-factored modules, leaving tea.py with the sole duty of re-exporting
  the public interface". `tea/machine.py` holds `Machine`, `Next`, `Request`;
  `tea/loop.py` holds `step` and its types; `tea.py` also re-exports `Pump`.

## Open Questions

- For the coordinator, not mine to edit: the ledger's PART_NO_WORLD! ("a part
  has no subscriptions") contradicts the owner's ruling above. Its spirit
  survives as "a part's demand goes to its parent; only the registered
  program's reaches the world". The composition law (translated superset,
  less what the parent meets) is a candidate claim and a Lean law for rung 3.
- For the coordinator: `docs/dev/unruled.kb/01-read-the-spec.md` links
  `python/tea.py`, which is now `python/tea/machine.py` and `python/tea/loop.py`.

- Unruled, for a unit of its own: how a program's level-input is read. The
  owner: `sample_level` "belongs as a method on Machine, except that it's
  definitionally impure", and "we're solving the problem that `subscriptions`
  solves for edge inputs an entirely different way for level inputs". Five
  forms were floated in the walk (capability `sample_level(world)`, a
  `level_subscription` constant, `Lazy(Level, now=browser.Now)`, typed field
  sources `now: Instant = read(browser.Now())`, and the status quo). Two
  reviewers then designed blind to them; both delete `sample_level`, the
  per-program level decoders in `replay.py`, and `Frames`:
  - Reviewer 1 (fable): the level type stays the declaration; a field's type
    names a host reading (`now: sources.Instant`), and a generic host fills the
    record from a per-arena `{type: reader}` map. `Frames` becomes
    `Watch(Instant)`, a subscription: "re-read me when this reading changes".
    Wire: `"Frames"` -> `{"Watch": "Instant"}`. Objection: the host boundary is
    checked at run time.
  - Reviewer 2 (opus): no level type; machine functions take `read`, a
    memoized reader (`read(Now())`), and the host watches what the views read,
    so `Frames` is derived. `Machine` loses its `LevelInput` parameter. Wire:
    `level_in` becomes a list of `{reading, value}`. Objection: the level-input
    is a capability, and what a call reads becomes part of the trace.
  - Mine, written before reading theirs: as reviewer 2. Agent-standing,
    vetoable: reviewer 2 at about 60%; reviewer 1 is the smaller, explicit step.

## Final report

None was written. The walk ended on 2026-12-04 with its second step under way,
and on 2026-12-05 the owner gave the Python to the session `python-rationalize`,
whose first commit (`72323b1`) is the walk's work as it stood. The rulings are
the Decisions above, and the commits are `691057f..8525224`. (The coordinator,
2026-12-07.)

[plan]: ../kernel-to-tea-bridge.md
