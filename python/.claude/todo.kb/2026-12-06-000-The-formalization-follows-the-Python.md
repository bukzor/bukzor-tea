---
managed-by: Skill(llm-subtask)
status: not-started
---

# The formalization follows the Python

**Priority:** after the Python settles (`../rationalize.md`)
**Complexity:** several units, across the spec, the Lean, the ledger and the traces
**Context:** the owner, 2026-12-06: "let's record a todo to update the
formaliztion side of things with changes we've made, with a skethced list of
things it needs notified about then leave tht for later and get it done in
python. The pyhthon will be referrnces for the formalization process when
making the policy/design updates."

## Problem Statement

Since 2026-12-05 the Python has been reshaped by the owner's reading test, and
several of its changes are changes of design, not of wording. The spec's prose,
the Lean under `docs/dev/mealy-kernel/`, the ledger and the traces still state
the older design. They are other writers' (the coordinator, the kernel
session), and neither has been told. When the Python settles, it is the
reference they update from.

## Current Situation

Where each change is recorded: the plan `../rationalize.md` (its rulings and
"For the owner"), and each unit's handoff file in `../rationalize.kb/`, whose
Final report says what the trace's JSON became.

## What the formalization needs to be told

A sketch. Each line is a change in `python/` and what it touches.

- [ ] A reply names the command it answers. No route, no `response_as`, no
      message constructor carried as data. Touches: `Tea/Program.lean` (`Cmd.reply`,
      `Route`, `onReply`), the ledger's REQ_RESP, ROUTE and DATA_PORTS, the
      spec's "A program". (Units 002.)
- [ ] An event names the subscription it came from. A subscription is typed by
      the value its events carry; there are no message kinds, and no class is
      written to a trace as a value. Touches: `Subs`/`Msg` in `Program`, the
      ledger's SOURCES_NAMED, the spec's TODO on where messages come from.
      (Unit 003.)
- [ ] Every command is answered once, one with no outcome too. Touches: the
      spec's rule that a reply to a command that wanted none is dropped, and
      the laws and traces written for it.
- [ ] No level-input. A machine is `init`, `update(state, message)`,
      `view(state)`, `subscriptions(state)`. The tick with no message is only
      the start. Touches: `Tea/Ports.lean` and `Program` (`Level`, `Option Msg`),
      `Loop`, every law that carries `level`; the ledger's EDGE_LEVEL, SHAPE,
      INIT_READS_WORLD, LEVEL_INPUT_ENCODING, D4_IS_LEVEL_INPUT, PART_NO_WORLD.
      Level-outputs stay. (Unit 010; not yet ruled as final.)
- [ ] A subscription is an object that says which events it matches (`Each`,
      `Sampled`); an event is an instance of its own class, and what a program
      causes is an event too. There is no command, reply or response.
- [ ] Two layers and a relation between them, by the owner's ruling. The
      formal layer: every subscription is a small machine (`Each` the trivial
      one; `Sampled` as the Python's `Sampling` defines it), over a source
      that may be dense. The fast layer: a host serves a subscription
      directly. Wanted: the equivalence, proven, of which the Python holds
      only a test (the program is given the same messages in the same order,
      and shows the same views). A home in the kernel's term language
      (`Mealy/Term.lean`, `Equiv.lean`, `Opt.lean`) is likely; the fit is
      unverified.
- [ ] A monitor: a machine wrapped so that it also yields a record of each
      call. Wants: the erasure law (a monitor changes nothing), and a
      definition of a trace as a run's inputs paired with its outputs, valid
      for a machine when replaying the inputs gives the outputs (the ledger's
      CHECK_BY_REPLAY as a property). The spec's traces become the records of
      the monitor on the program. Touches: `Tea/Trace.lean`, `TraceGen.lean`,
      `TeaTrace.lean`, `Wire.lean`, `Data.lean`. (In flight.)
- [ ] The trace's JSON, as each unit left it; every trace under
      `spec/*/traces/` regenerated. Ten replay tests fail until then.
- [ ] Small: the spec's `Reply(tag)` is the Python's `Response`; its pump rule 4
      compares views by data equality where the Python uses `==`; the spec's
      `level_out` key has no `level_in` beside it; module docstrings cite spec
      sections still written in the `Dispatch` design.
- [ ] The TypeScript binding follows the same reference.

## Ideas

Not committed; for the formalization to take or leave.

- [ ] View and subscriptions are one thing: each is a function of state that
      shows something to someone, the view to whoever reads the program, the
      subscriptions to its host. So a tea machine is a mealy machine with one
      thing it shows, of which its subscriptions are the part addressed to
      the host. The Lean already has them near this (`Tea/Ports.lean`, one
      output of the machine). The Python keeps two methods, because they read
      better in a program. (The coordinator's idea, 2026-12-06; the owner:
      "add it as an idea to the formalization todo list".)

## Open Questions

Unruled in the Python, so not yet anything to formalize:

- Whether the host answers with the reply itself, so that tags, `Response` and
  the loop's record of unanswered commands go (and the Lean's tag laws with them).
- What starts a program, now that the only tick with no message is the first.
- `step` passes on an event from a subscription no longer held, though it
  drops a response nobody is owed.

## Success Criteria

- [ ] The coordinator has this list and has turned it into units of its own.
- [ ] The replay tests pass against regenerated traces.
