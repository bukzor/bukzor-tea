---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/ask.py # as of commit fae2cef; copy from that commit, since python/ is being changed while you work
  - python/canvas.py
  - python/tea/ # host.py, loop.py, machine.py, pump.py, sampling.py, as of fae2cef
  - python/.claude/rationalize.kb/2026-12-06-012-a-command-only-causes.md # what the library just became
---

# Probe: an event is an instance of its own class

**Parent:** [the plan](../rationalize.md) (fourteenth; a probe, which changes nothing in `python/`)

## Problem Statement

The owner proposed, as a strawman: "Returning Event from update means: I hereby
cause this event. Returning Event form subscriptions means: I want to know
about the result of such events. In that world, I don't see that Command is
necessary to hold as a separate thing? In fact it's useful to have them match
across update and subscriptions." Then: "if we could have the `Add(_)` out of
`match Add(_)` as a vlaue, it would be perfect for use as subscription."

In Python the value of the pattern "any `Add`" is the class `Add`. That gives
a form with no `tea.Event` wrapper, no `Subscription` and no `Command`:

    type Message = Ask | Doubled

    def update(self, total, message):
        match message:
            case Ask(n):
                return total, (Double(n), Log(n))
            case Doubled(n, doubled):
                return total + doubled, ()

    def subscriptions(self, total):
        return (Ask, Doubled)

An event is a frozen dataclass instance. `update` returns the events it causes
and is given events of the classes it holds. The owner must judge this against
what `python/` has now, and the cost is known in outline: classes are values
again (in `subscriptions`, and by name in a trace), which unit 003 removed on
the owner's worry that it "smells a bit too much of `pickle.dumps`". The
difference claimed is that a class here is a tag to match against, never
something called to build a value. Test that claim in code.

Build it in `trash/event-class-probe/` at the repo root: the library, `ask.py`,
`canvas.py` with the time sampled at frames and keys as it is now, and a
scripted run of each that asserts what it shows. Clean under the checker
settings in `python/pyproject.toml`. Copy what you start from out of commit
`fae2cef` with `git show`, not from the working tree.

Report, in the Final report, with the lines quoted:

- Each program beside today's, line counts, and the lines that read better
  and worse.
- What `subscriptions` and `step` are typed as, and whether `step` still needs
  the unchecked narrowing (`is_message_by_assumption`) or can now check, at run
  time, that an event is of a class the program holds.
- Sampling: what `Sampled(...)` and the reading of the time become when
  streams are classes.
- Where a class is called by a name read from data, if anywhere. Reading a
  trace back must build `Doubled(5, 10)` from JSON; say exactly what that takes
  and whether it is the thing the owner objected to.
- A pattern with a field filled ("only the `r` key") has no typed value in
  Python. Say whether either program wants one.
- Which form you would hand a first reader, with your confidence.

**Scope (only these files):** `trash/event-class-probe/**` (untracked), this file.

## Steps

- [x] `trash/event-class-probe/`: library, programs, trace writer/replayer
      (`replay.py`), scripted runs (`probe_test.py`); `fae2cef` copied to `baseline/`

## Decisions

- `Machine[State, Message, View, Caused]`; `subscriptions -> Sequence[type[Message]]`.
  No `Event`, `Subscription` or `Command` class. Ask's `Ask(n)`, `Doubled(n, doubled)`.
- A `Sampled` stream is the generic class given arguments, `Sampled[Time, KeyDown]`;
  its event `Sampled(reading, at)` holds the trigger event whole. `is_of` checks such a
  stream's arguments against the fields its parameters type.
- Wire: an event is `"Frame"` or `{"KeyDown": {"key": "r"}}`; a stream its class name.

## Open Questions

- A pattern with a field filled has no form here, nor a configured source
  (`Interval(16)`, a URL). Neither program wants one ("only `r`" is the keymap's job
  in `update`); the first slightly-general host will.
- Two held classes with one `__name__` break reading a trace back (asserted).

## Final report

Checks clean (pyright, ruff, format); pytest 11 passed. Lines, probe vs `fae2cef`:
`ask.py` 74/77, `canvas.py` 206/217, `machine.py` 30/47, `loop.py` 51/56,
`host.py` 73/76, `sampling.py` 153/154.

Better: `case Ask(n):`, `return (Ask, Doubled)`, and in the canvas
`case tea.Sampled(tea.Time() as time, browser.KeyDown(key)):` for
`tea.Event(tea.Sampled(tea.Time(), at=browser.KeyDowns()), tea.Sample(now, at=key))`.
The clock's frame case `tea.Sampled(tea.Time(now), browser.Frame())` replaces
`tea.Event(_, tea.Sample(now))  # a frame`. The checker now proves the canvas's match
exhaustive, so `case _: raise AssertionError(msg)` went. Worse:
`TimeAtKeyDown = tea.Sampled[tea.Time, browser.KeyDown]` is an implicit alias, a type
and a value at once (a `type` statement cannot be a value); `Sequence[type[Never]]`;
`type[...]` in every `subscriptions`.

Typing: `step(program, state, event: object | None)`. `is_message_by_assumption` is
gone. `is_held(event, streams) -> TypeIs[Message]` checks at run time and narrows;
`Sampling` checks its own `Sampled(reading, at)` against the stream it waited on.
The cost is `host.is_of`, ~20 lines of introspection (`get_origin`, `__type_params__`,
`get_type_hints`). A `Literal` argument (`TimeAtAction`) is not checkable, but only
the canvas builds and reads those.

Sampling: `Sampled(Time(), at=KeyDowns())` becomes `Sampled[Time, KeyDown]`, and
`Sample(now, key)` becomes `Sampled(Time(now), KeyDown(key))`. `Read(source: type[object])`
holds a class as a field, written `{"Read": {"source": "Time"}}`; the host compares
`read.source is tea.Time`. It does not call it.

Calling a class: the loop and `Sampling` never call a held class. A test replaces
each held class's `__init__` with one that raises, and both programs still run
(mutation: rebuilding the event in `step` fails it). One call exists:
`replay.decode_event`, which looks up `{"Doubled": {...}}` by `__name__` among the
classes held at the previous line, then calls `Doubled(**fields)`. `fae2cef` does
the same call, `Doubling(**...)` in `decode`, but reaches the class through
`value_type(subscription)`. This is not what `pickle` does: the lookup is over a
closed set the program named, only replay does it, and a frozen dataclass's
constructor only assigns fields.

I would hand a first reader the class form, at 75%: the programs read as the
owner's strawman reads. Against it: the configured-source gap above, and the
implicit alias.
