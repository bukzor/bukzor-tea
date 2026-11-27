---
label: SYNC_READS
standing: open
why:
  - ../python-implementation.md
---

# How does a program read the clock or a random number?

This is the spec's D4, "Synchronous reads". `update` is pure, so it cannot
call `Date.now()` or `Math.random()`. The question is whether such a read
is a command whose reply arrives as a message, or something lighter. Two
candidates:

- [Read command][cmd]: a read is a command like any other. Its handler
  replies at once, and the reply is a message the loop puts on the
  running drain's queue.
- [Seed in the model][seed]: randomness is computed inside `update` from a
  seed kept in the model, with a pure generator, so no command is made.
  The clock still needs one of the other mechanisms.

| | Read command | Seed in the model |
|---|---|---|
| Needs a handler | yes, one per kind of read | no, for random numbers |
| The value reaches `update` | in the next message of the same drain | in the same call |
| Test with plain equality | yes, a fake reply | yes, and deterministic by construction |
| Works for the current time | yes | no, a time must still come by a command or subscription |
| Works for any other external read | yes | no |
| Needs the user to thread a seed | no | yes, and a first seed from somewhere |
| Tried in code | the acceptance programs' random command; synchronous replies in the loop | not tried; Elm's random generator is that shape |

**The evidence is thin.** The spikes used a random-number command in their
acceptance programs, and the loop spike tested that a handler's
synchronous reply is queued behind the running message and processed
before `render` ([ordering][order]). Nothing measured what a read command
costs a program in lines, tests or latency, and nobody built the seed
variant. The only outside evidence is that Elm makes reads commands or
tasks, and that its random `Generator` is also a pure value
([prior art][pa]).

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend the [read
> command][cmd]. The loop already makes a synchronous reply safe, one
> mechanism covers the clock, a random number and any other read, and
> nothing in the spec changes. The seed variant is a good option for random
> numbers only, and could be added as an adapter later without a core
> change. The user can veto this; what would settle it is a program that
> uses both.

## Ruling

[cmd]: sync-reads.kb/read-command.md
[seed]: sync-reads.kb/seed-in-model.md
[order]: ../findings.kb/reconcile-and-render-per-drain.md
[pa]: ../findings.kb/prior-art-sync-reads.md
