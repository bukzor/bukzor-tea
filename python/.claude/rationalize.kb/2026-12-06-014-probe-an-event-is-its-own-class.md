---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
